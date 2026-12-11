# User guide

InsightNexus opens on the climate domain. The header labels all content as synthetic data. Every group is fictional and every observation is generated independently.

## Explore the data

1. Select Climate, Appointment attendance or Retail in Domain.
2. Select a fictional group; changing domains resets the group choices.
3. Select All years or an individual year from 2023 to 2025.
4. Read the metric, accepted observation count and missing month count.
5. Inspect the monthly chart and expand View exact values to read individual month slots.

The metric is a count-weighted temperature mean in Celsius, pooled attendance percentage, or raw sales sum depending on the domain. It is not an average of all groups. Domain-wide quality counters remain fixed when filtering a group or year; they describe rejected inputs for the selected domain.

A missing month is shown as a gap, not a zero. A zero value is an actual accepted observation or aggregate. The chart connects only adjacent observed points. Attendance uses a 0–100 axis; sales start at zero; temperature axes adapt to the selected series. Compare actual axis labels rather than visually equating heights across domains.

## Export

Select Export aggregate CSV after choosing filters. The download contains month, value, unit, observations and provenance. Blank values indicate missing months; the provenance column is synthetic. The filename identifies the fictional aggregate export. No individual observation records are exported. The application has no upload control or account system.

## Accessibility and limits

Tab through native controls; the skip link moves focus to the main region. Use the exact-value table as an alternative to chart interpretation. On smaller displays the layout stacks and the table can scroll independently. See [accessibility](ACCESSIBILITY.md) and [methods](METHODS.md). No forecast, diagnosis, patient-risk advice or real business conclusion follows from these examples.
