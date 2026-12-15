"""Aggregate fictional observations. Invalid rows are excluded, not imputed."""
from collections import defaultdict
from decimal import Decimal, ROUND_HALF_UP
from statistics import fmean
from .quality import parse_date, number, label, quality, month_key, months
from .fixtures import REGIONS, CLINICS, CATEGORIES, START, END

def date_in_period(value):
    d=parse_date(value)
    if not START<=d<=END:
        raise ValueError("outside_period")
    return d

def climate(rows):
    bins=defaultdict(list); errors=[]; valid=0
    for r in rows:
        try:
            d=date_in_period(r.get("date"))
            group=label(r.get("region"),"region",REGIONS)
            temp=number(r.get("celsius"),"celsius")
        except ValueError as e:
            errors.append(str(e));continue
        bins[group,month_key(d)].append(temp);valid+=1
    groups=[]
    for group in REGIONS:
        points=[]
        for m in months(START,END):
            vals=bins[group,m]
            points.append({"month":m,"value":round(fmean(vals),3) if vals else None,"n":len(vals)})
        groups.append({"name":group,"points":points})
    return {"unit":"°C","metric":"Mean observed temperature","groups":groups,
            "quality":quality(len(rows),valid,errors)}

def attendance(rows):
    bins=defaultdict(list);errors=[];valid=0
    for r in rows:
        try:
            d=date_in_period(r.get("appointment"))
            scheduled=parse_date(r.get("scheduled"))
            group=label(r.get("clinic"),"clinic",CLINICS)
            if scheduled>d:raise ValueError("negative_wait")
            if type(r.get("attended")) is not bool:raise ValueError("invalid_attendance")
        except ValueError as e:
            errors.append(str(e));continue
        bins[group,month_key(d)].append((r["attended"],(d-scheduled).days));valid+=1
    groups=[]
    for group in CLINICS:
        points=[]
        for m in months(START,END):
            vals=bins[group,m]; n=len(vals); attended=sum(x[0] for x in vals)
            points.append({"month":m,"value":round(100*attended/n,3) if n else None,
                "n":n,"attended":attended,"mean_wait_days":round(fmean(x[1] for x in vals),3) if n else None})
        groups.append({"name":group,"points":points})
    return {"unit":"%","metric":"Appointment attendance rate","groups":groups,
            "quality":quality(len(rows),valid,errors)}

def retail(rows):
    bins=defaultdict(list);errors=[];valid=0
    for r in rows:
        try:
            d=date_in_period(r.get("date"))
            group=label(r.get("category"),"category",CATEGORIES)
            raw_sale=r.get("sales")
            number(raw_sale,"sales")
            amount=Decimal(str(raw_sale))
            if amount<0:raise ValueError("negative_sales")
            if amount != amount.quantize(Decimal(".01"),rounding=ROUND_HALF_UP):
                raise ValueError("sales_precision")
        except (ValueError,ArithmeticError) as e:
            errors.append(str(e) if isinstance(e,ValueError) else "invalid_sales");continue
        bins[group,month_key(d)].append(amount);valid+=1
    groups=[]
    for group in CATEGORIES:
        points=[]
        for m in months(START,END):
            vals=bins[group,m]
            points.append({"month":m,"value":float(sum(vals,Decimal(0))) if vals else None,"n":len(vals)})
        groups.append({"name":group,"points":points})
    return {"unit":"sales units","metric":"Total raw sales","groups":groups,
            "quality":quality(len(rows),valid,errors)}
