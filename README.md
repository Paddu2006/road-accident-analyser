# Road Accident Analyser — India

Analysing road accident patterns across Indian states — causes, timing, severity and vehicle types — to identify where intervention is needed most.

## Overview

India accounts for about 11% of global road accident deaths despite having only 1% of the world's vehicles. This project analyses accident patterns to answer the questions that matter — what causes most accidents, when are roads most dangerous, and which states need urgent attention.

## Key Findings

| Finding | Result |
|---------|--------|
| Total accidents analysed | 1,000 |
| Total deaths | 4,563 |
| Total injuries | 11,868 |
| Top cause | Over Speeding — 289 accidents |
| Most dangerous state | Uttar Pradesh — 536 deaths |
| Deadliest time | Morning 6-9am — 1,014 deaths |
| Most involved vehicle | Bus — 214 accidents |

The most surprising finding — morning rush hour is more deadly than late night. Most people assume night driving is most dangerous. The data says otherwise.

## Charts

### Accident Causes
![Accident Causes](accident_causes.png)

### Deaths by State
![Deaths by State](deaths_by_state.png)

### Deaths by Time of Day
![Deaths by Time](deaths_by_time.png)

### Severity Distribution
![Severity Distribution](severity_distribution.png)

## How to Run

1. Clone the repository
   git clone https://github.com/Paddu2006/road-accident-analyser.git

2. Go into the folder
   cd road-accident-analyser

3. Install dependencies
   pip install pandas numpy matplotlib

4. Run the analysis
   python accident_analysis.py

## Tech Stack
Python, Pandas, NumPy, Matplotlib

## What I Learned
- How to generate realistic domain-specific data for analysis
- How accident patterns reveal counterintuitive insights
- How data can drive road safety policy decisions
- How visualisation makes complex safety data immediately actionable

## License
MIT License
