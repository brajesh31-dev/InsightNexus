"""Browser regression checks. No real data or external page requests."""
import argparse
import csv
import io
from functools import partial
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from pathlib import Path
from tempfile import TemporaryDirectory
from threading import Thread
from urllib.parse import urlsplit
from playwright.sync_api import sync_playwright,expect
from build_site import build,ALLOWLIST
from insightnexus.report import report

LIVE="https://brajesh31-dev.github.io/InsightNexus/"

def verify(browser,url,sha,width,height):
    context=browser.new_context(viewport={"width":width,"height":height},has_touch=width<500,
        reduced_motion="reduce",accept_downloads=True)
    page=context.new_page();unexpected=[];errors=[];failed=[]
    origin=urlsplit(url)
    def allowed(u):
        d=urlsplit(u)
        return (d.scheme,d.netloc)==(origin.scheme,origin.netloc) and d.path.startswith(origin.path) and d.path.removeprefix(origin.path) in ALLOWLIST|{""}
    def route(r):
        if allowed(r.request.url):r.continue_()
        else:unexpected.append(r.request.url);r.abort()
    page.route("**/*",route)
    page.on("request",lambda r:unexpected.append(r.url) if not allowed(r.url) else None)
    page.on("pageerror",lambda e:errors.append(str(e)))
    page.on("response",lambda r:failed.append(r.url) if r.status>=400 else None)
    response=page.goto(url,wait_until="networkidle")
    assert response and response.ok
    expect(page.locator("#status")).to_contain_text("synthetic data only")
    assert context.request.get(url+"build-info.json",max_redirects=0).json()=={"commit":sha,"scope":"synthetic-only"}
    actual=context.request.get(url+"aggregates.json",max_redirects=0).json()
    assert actual==report()
    for name in ("LICENSE","NOTICE.md"):
        notice=context.request.get(url+name,max_redirects=0)
        assert notice.ok and notice.text()==(Path(__file__).resolve().parents[1]/name).read_text(encoding="utf-8"), name
    assert page.title()=="InsightNexus — Synthetic Analytics Studio"
    page.keyboard.press("Tab");expect(page.locator(".skip")).to_be_focused()
    page.keyboard.press("Enter");expect(page.locator("#main")).to_be_focused()
    page.keyboard.press("Tab");expect(page.locator("#domain")).to_be_focused()
    assert page.locator("#domain").evaluate("(e)=>getComputedStyle(e).outlineStyle==='solid'")
    for key,unit in [("climate","°C"),("attendance","%"),("retail","sales units")]:
        page.locator("#domain").select_option(key)
        page.locator("#year").select_option("2024")
        page.locator("#group").select_option("1")
        expect(page.locator("#unit")).to_have_text(unit)
        expect(page.locator("#values tr")).to_have_count(12)
        expect(page.locator("#excluded")).to_have_text("2")
        expect(page.locator("#chart svg")).to_be_visible()
        points=actual["domains"][key]["groups"][1]["points"][12:24]
        expect(page.locator("#gaps")).to_have_text(str(sum(p["value"] is None for p in points)))
        expect(page.locator("#count")).to_have_text(f'{sum(p["n"] for p in points):,}')
        with page.expect_download() as dl:page.locator("#export").click()
        with TemporaryDirectory() as tmp:
            path=Path(tmp)/"aggregate.csv";dl.value.save_as(path)
            rows=list(csv.DictReader(io.StringIO(path.read_text())))
            assert len(rows)==12 and all(r["provenance"]=="synthetic" and r["unit"]==unit for r in rows)
            assert [r["month"] for r in rows]==[p["month"] for p in points]
            for row,p in zip(rows,points):
                assert int(row["observations"])==p["n"]
                assert (row["value"]=="" if p["value"] is None else float(row["value"])==p["value"])
        expect(page.locator("#status")).to_have_text("Synthetic aggregate CSV exported.")
    page.locator("summary").click()
    expect(page.locator("#values")).to_be_visible()
    assert page.evaluate("document.documentElement.scrollWidth<=innerWidth")
    assert page.evaluate("matchMedia('(prefers-reduced-motion: reduce)').matches")
    assert not unexpected,unexpected
    assert not errors,errors
    assert not failed,failed
    context.close()
    print(f"PASS browser {width}x{height}: exact SHA, synthetic aggregates, domain/group/year filters, units, gap counts, CSV, license and notices, keyboard focus, reduced motion, no unexpected requests")

def verify_zero_retail(browser,url):
    # This test uses loopback only: never replace the live site's report.
    context=browser.new_context(viewport={"width":390,"height":844})
    page=context.new_page()
    fixture=report()
    for point in fixture["domains"]["retail"]["groups"][0]["points"]:
        if point["value"] is not None:
            point["value"]=0
    origin=urlsplit(url)
    def route(r):
        target=urlsplit(r.request.url)
        if (target.scheme,target.netloc)!=(origin.scheme,origin.netloc):
            r.abort()
        elif r.request.url==url+"aggregates.json":
            r.fulfill(json=fixture)
        else:
            r.continue_()
    page.route("**/*",route)
    try:
        assert page.goto(url).ok
        expect(page.locator("#status")).to_contain_text("synthetic data only")
        page.locator("#domain").select_option("retail")
        expect(page.locator("#metric")).to_have_text("0")
        labels=page.locator("#chart svg text").all_text_contents()
        assert labels and not any(label.startswith("-") for label in labels),labels
    finally:
        context.close()
    print("PASS zero-only retail chart: observed zero retained, no negative sales axis")


def checks(url,sha,zero_fixture=False):
    with sync_playwright() as p:
        browser=p.chromium.launch()
        for w,h in [(1440,900),(390,844)]:verify(browser,url,sha,w,h)
        if zero_fixture:verify_zero_retail(browser,url)
        browser.close()

if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument("--live",action="store_true")
    parser.add_argument("--expected-sha")
    args=parser.parse_args()
    if args.live:
        if not args.expected_sha:parser.error("--live requires --expected-sha")
        checks(LIVE,args.expected_sha)
    else:
        with TemporaryDirectory() as tmp:
            sha=build(Path(tmp)/"InsightNexus")
            server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=tmp))
            Thread(target=server.serve_forever,daemon=True).start()
            try:checks(f"http://127.0.0.1:{server.server_port}/InsightNexus/",sha,zero_fixture=True)
            finally:server.shutdown()
