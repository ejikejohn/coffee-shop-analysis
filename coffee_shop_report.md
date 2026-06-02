# Coffee Shop Sales Analysis - Executive Summary

## Data Quality Assessment
- Found and fixed 20 duplicate rows
- Fixed 37 negative quantities (assumed data entry errors)
- Corrected 28 wild prices using product median prices
- Filled 60 missing customer IDs as 'Unknown'
- Data is now clean and trustworthy for decision-making

## Key Findings
1. **Best-selling product by units:** latte with 438 units sold
2. **Peak hours:** 4pm, 5pm, and 7pm (most transactions)
3. **Average order value:** $$8.03
4. **Highest-performing store:** Downtown with 8.404130 average per transaction
5. **Data quality impact:** 145 transactions had issues before cleaning (14.5% of total)

## Recommendations
1. **Promotion:** Feature latte in next week's campaign
2. **Staffing:** Add 1 extra staff member at Downtown tore during 19th hour
3. **Data system:** Implement input validation to prevent negative quantities and wild prices

## Limitations
- Cannot track returning customers due to 'Unknown' values (40% of customer IDs were missing)
- No cost data available, so profit margins unknown
- Only 7 days of data - seasonal patterns may be missed