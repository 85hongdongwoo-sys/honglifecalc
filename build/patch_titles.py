#!/usr/bin/env python3
"""Rewrite search snippets (title + meta description + og/twitter) of pages that already sit on
page 1 of Google (avg position 6-13) but get no clicks. Rule (2026-12-10, user): short title (<=60 chars) with the
search phrase first and a reason to click; don't give the whole answer away; description (<=160) says what the
reader can work out for themselves on the page. Numbers only from the page itself; never invent figures.
2026-12-12 (user): lead with the phrase people actually type (how much, how long, test, after tax) instead of "Calculator"; keep "Calculator" only where it is itself the main search (slope, time, MELD, cell doubling).
Run at deploy before patch_hreflang.py:  python3 build/patch_titles.py _site"""
import html, pathlib, re, sys

SITE = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "_site")

T = {
    # 2026-12-27 batch (25): no-impression pages only — en/health parent & everyday (how much formula/breast milk, how long caffeine, how heavy weighted blanket, when can I refill), en/money (actual cash value, earnest money, basis points to percent, formula for coupon/ARV/cash on cash/after-tax cost of debt); no 'Calculator' kept
    'en/health/baby-formula-calculator.html': (
        'Baby Formula Chart: How Much per Feed and per Day',
        "Enter your baby's weight, age (0–6 months) and feeds per day to see a typical formula range per feed and per day, using the AAP and UK guides."),
    'en/health/babys-milk-intake-calculator.html': (
        'How Much Breast Milk per Day? Per Bottle by Age and Weight',
        "Enter your baby's weight, age group and feeds per day to see a typical breast milk intake per day and per bottle for an exclusively breastfed baby."),
    'en/health/coffee-kick-calculator.html': (
        'How Long Does Caffeine Stay in Your System? Track Your Cups',
        'Add your body weight, mg per cup, number of cups and hours between them to see how much caffeine is left now and at bedtime, with a half-life you can change.'),
    'en/health/drug-half-life-calculator.html': (
        'Drug Half-Life: How Much Is Left After Each Hour',
        "Enter a medicine's elimination half-life and the hours since it was taken to see how much of a single dose is still in the body, as a share or in your own unit."),
    'en/health/adjusted-age-calculator.html': (
        'How to Calculate Corrected Age for a Premature Baby',
        "Enter the birth date and weeks of pregnancy at birth to see your baby's corrected and actual age, weeks born early, original due date and postmenstrual age."),
    'en/health/breastfeeding-calorie-calculator.html': (
        'How Many Calories While Breastfeeding? Your Daily Need',
        "Enter your age, height, weight, activity level and baby's age to estimate your daily calorie need while breastfeeding, using the 2023 Dietary Reference Intakes."),
    'en/health/weighted-blanket-calculator.html': (
        'How Heavy Should a Weighted Blanket Be? By Body Weight',
        "Enter body weight and whether it's for an adult or child to see a suggested blanket weight, about 10% by default, and the nearest common size in pounds."),
    'en/health/treadmill-calorie-calculator.html': (
        'How Many Calories on a Treadmill? By Speed and Incline',
        'Enter your weight, speed, incline and minutes, walking or running, to estimate calories burned and METs with the ACSM metabolic equations.'),
    'en/health/noise-exposure-time-calculator.html': (
        'Noise Exposure Limits: How Long Is OK at Each dBA?',
        'Enter a noise level in dBA to see how many hours a day you can be exposed before the limit, and your daily noise dose, under NIOSH and OSHA limits.'),
    'en/health/prescription-refill-calculator.html': (
        'When Can I Refill My Prescription? Earliest Refill Date',
        "Enter the fill date, days' supply and the share your plan requires used to see when you run out, the likely earliest refill date and when to reorder."),
    'en/health/weight-loss-percentage-calculator.html': (
        'How to Calculate Weight Loss Percentage and Weekly Rate',
        'Enter your starting and current weight to see the share of weight you have lost, your average weekly rate and how far along you are toward a goal weight.'),
    'en/health/healthy-coffee-calculator.html': (
        'How Many Calories in Coffee With Milk and Sugar?',
        'Choose the milk type and amount, cream, sugar and syrup to add up the calories and added sugar in your coffee, per cup and per day.'),
    'en/money/actual-cash-value-calculator.html': (
        'Actual Cash Value: How Much Might Insurance Pay?',
        "Enter the replacement cost, the item's age and useful life, any depreciation cap and your deductible to estimate the actual cash value an insurer may pay."),
    'en/money/appliance-depreciation-calculator.html': (
        'Appliance Depreciation: How Much Is It Worth Now?',
        "Enter the purchase price, purchase date, useful life and salvage value to see an appliance's current value with straight-line depreciation."),
    'en/money/basis-point-calculator.html': (
        'Basis Points to Percent: What a Rate Move Costs You',
        'Convert basis points to percentage points and back, and see how a rate change affects yearly interest and loan payments on your own amount.'),
    'en/money/earnest-money-calculator.html': (
        'How Much Earnest Money? Deposit and Cash Due at Closing',
        'Enter the purchase price and the earnest money, down payment and closing cost percentages to see the deposit and how much cash is still due at closing.'),
    'en/money/finance-charge-calculator.html': (
        'How to Calculate Finance Charge on a Loan, With APR',
        'Enter the loan amount, rate, term and prepaid fees to see the finance charge, the total dollar cost of credit under US Truth in Lending rules, and the APR.'),
    'en/money/discretionary-income-calculator.html': (
        'How to Calculate Discretionary Income for Student Loans',
        'Enter your AGI, family size, state and repayment plan to see your discretionary income and the monthly IBR, PAYE or ICR payment on US federal loans.'),
    'en/money/income-replacement-ratio-calculator.html': (
        'How Much Do I Need to Retire? Income Replacement Ratio',
        'Enter your pre-retirement income, a target ratio and expected Social Security to see your yearly retirement income goal and the savings needed for the gap.'),
    'en/money/coupon-payment-calculator.html': (
        'Coupon Payment Formula: Bond Interest per Period and Year',
        'Enter face value, coupon rate, coupons per year, bonds held and years left to see the coupon per period and per year and the total coupons until maturity.'),
    'en/money/bitcoin-etf-calculator.html': (
        'Bitcoin ETF Returns: What Fees Cost You Over Time',
        'Enter the amount invested, buy price, a bitcoin price to test, the expense ratio and years held to see what your spot bitcoin ETF could be worth after fees.'),
    'en/money/gift-of-equity-calculator.html': (
        'How Does a Gift of Equity Work? Buying From Family',
        "Enter the appraised value, the price your relative asks, your own cash and your loan's required equity to see the gift, the loan, LTV and any extra cash needed."),
    'en/money/arv-calculator.html': (
        'After Repair Value (ARV) Formula and the 70% Rule',
        "Enter sale prices and floor areas of renovated comps, your property's size and repair cost to estimate ARV and a maximum purchase price under the rule you pick."),
    'en/money/cash-on-cash-return-calculator.html': (
        'Cash on Cash Return Formula for Rental Property',
        'Enter purchase price, down payment, mortgage, rent, vacancy and monthly costs to see your yearly pre-tax cash flow as a return on the cash you put in.'),
    'en/money/after-tax-cost-of-debt-calculator.html': (
        'After-Tax Cost of Debt Formula: What a Loan Really Costs',
        'Enter the pre-tax rate, or yearly interest and total debt, plus your marginal tax rate to see how deductible interest lowers the true cost of borrowing.'),
    # 2026-12-26 batch (25): no-impression pages only — en/money investing terms ('formula' beats 'calculator' for Sharpe, Sortino, drawdown, EV/EBITDA), uk/au/ca running costs, car loan, fuel, mortgage, overtime; 'Calculator' kept for zero coupon bond, DTI, YTM, Kelly, Monte Carlo, DCF, Canada mortgage, time and a half
    'en/money/dupont-roe-calculator.html': (
        'DuPont Analysis: Split ROE Into Margin, Turnover, Leverage',
        'Enter net income, revenue, total assets and equity to see ROE broken into net margin, asset turnover and equity multiplier, plus ROA. Works in any currency.'),
    'en/money/ev-ebitda-calculator.html': (
        'EV to EBITDA Formula: Enterprise Value Multiple',
        'Enter market cap, debt, cash, minority interest and EBITDA to get enterprise value and the EV/EBITDA multiple, step by step. Works in any currency.'),
    'en/money/max-drawdown-calculator.html': (
        'Maximum Drawdown Formula: Worst Peak-to-Trough Fall',
        'Paste portfolio values in time order to see the max drawdown, where it happened, the gain needed to recover and the total return from first to last value.'),
    'en/money/sortino-ratio-calculator.html': (
        'Sortino Ratio Formula: Return per Unit of Downside Risk',
        'Enter annual return, target or risk-free return and downside deviation to get the Sortino ratio, and see why it counts only the falls below your target.'),
    'en/money/zero-coupon-bond-calculator.html': (
        'Zero Coupon Bond Calculator: Price Today From the Yield',
        'Enter face value, yield, years to maturity and annual or semi-annual compounding to see the price today, the discount, implied interest and Macaulay duration.'),
    'en/money/sharpe-ratio-calculator.html': (
        'Sharpe Ratio Formula: Is the Return Worth the Risk?',
        'Enter annual return, risk-free rate and volatility (standard deviation) to get the Sharpe ratio with a simple rating, so you can compare funds on one scale.'),
    'en/money/debt-repayment-capacity-calculator.html': (
        'Debt to Income Ratio Calculator: Front-End and Back-End DTI',
        'Enter gross monthly income, housing payment, other debts and living costs to see front-end and back-end DTI, money left over and payment limits at 36% and 43%.'),
    'en/money/bond-ytm-calculator.html': (
        "YTM Calculator: Yield to Maturity From a Bond's Price",
        'Enter bond price, face value, coupon rate, years left and coupons per year to solve the exact yield to maturity, the current yield and a quick approximation.'),
    'en/money/interest-cost-ratio-calculator.html': (
        'Total Interest on a Loan: How Much Is Interest vs Principal?',
        'Enter loan amount, rate and term to see the monthly payment, the total repaid and interest as a share of the amount borrowed and of everything you pay.'),
    'en/money/bond-duration-price-calculator.html': (
        'Bond Price Change Formula: Duration and Convexity',
        'Enter modified duration, optional convexity, the yield change in percentage points and the price now to estimate the % change and the new bond price.'),
    'en/money/dividend-yield-payout-calculator.html': (
        'Dividend Yield & Payout Ratio: Is the Dividend Sustainable?',
        'Enter dividend per share, share price and earnings per share to get dividend yield, payout ratio, retention ratio and dividend cover in one go.'),
    'en/money/funding-rate-arbitrage-calculator.html': (
        'Funding Rate Arbitrage: Net Return After Fees',
        'Enter position size, funding rate per 8 hours, days held and trading fees to estimate the funding collected, the net after fees and the return on both legs.'),
    'en/money/kelly-criterion-calculator.html': (
        'Kelly Criterion Calculator: How Much of Your Capital to Bet',
        'Enter win probability, win/loss ratio and the fraction of Kelly to use to get the full Kelly bet size, your fractional Kelly stake and the edge per unit staked.'),
    'en/money/securities-lending-income-calculator.html': (
        'Securities Lending Income: How Much Do Lent Shares Earn?',
        "Enter the value of shares lent, the annual lending fee, your share of the fee and days lent to see the gross fee, the broker's cut, your income and the yield."),
    'en/money/portfolio-rebalancing-calculator.html': (
        'How to Rebalance a Portfolio: Buy and Sell Amounts',
        'Enter the value and target % of up to three assets plus any new cash to see how much to buy or sell of each to get back to your chosen mix.'),
    'en/money/bond-tent-calculator.html': (
        'Bond Tent Strategy: Bond Share Before and After Retiring',
        'Enter your age, retirement age, bond % now, at retirement and 10 years later, plus portfolio value, to draw the glide path and the bonds held at retirement.'),
    'en/money/retirement-monte-carlo-calculator.html': (
        'Monte Carlo Retirement Calculator: Will My Money Last?',
        'Enter your portfolio, first-year withdrawal, average real return, volatility and years to run random return paths and see the success rate and ending balances.'),
    'en/money/discounted-cash-flow-calculator.html': (
        'DCF Calculator: Intrinsic Value per Share, Two-Stage Model',
        "Enter last year's free cash flow, growth, forecast years, terminal growth, WACC, net debt and shares to get enterprise value, equity value and value per share."),
    'uk/electricity-cost-calculator.html': (
        'Cost to Run an Appliance UK: per Hour, Day and Year',
        'Enter watts, hours of use and your unit rate to see what an appliance costs per hour, day, month and year, with kettle, heater, dryer and shower examples.'),
    'au/electricity-cost-calculator.html': (
        'Cost to Run an Appliance Australia: per Hour, Day and Year',
        'Enter watts, hours of use and your electricity rate to see what an appliance costs per hour, day and year, with appliance examples and 2026–27 default prices.'),
    'au/car-loan-calculator.html': (
        'Car Loan Repayments Australia: Weekly, Fortnightly, Monthly',
        'Enter loan amount, rate, a 3, 4, 5 or 7 year term and an optional balloon to see weekly, fortnightly or monthly repayments, plus how much the rate matters.'),
    'au/fuel-cost-calculator.html': (
        'Trip Fuel Cost Australia: Total Cost and Split per Person',
        'Enter distance, L/100 km and fuel price per litre to see what a trip costs in fuel and how much each person pays when you split it.'),
    'uk/fuel-cost-calculator.html': (
        'Journey Fuel Cost UK: Miles, MPG and Cost per Person',
        'Enter distance, mpg or L/100 km and the pump price to see what a journey costs in fuel, the cost per mile, a return option and the split between passengers.'),
    'ca/mortgage-calculator.html': (
        'Mortgage Calculator Canada: Monthly or Bi-Weekly Payment',
        'Enter price, down payment, rate and 25 or 30 years to see your payment with semi-annual compounding, CMHC insurance, bi-weekly options and total interest.'),
    'uk/overtime-calculator.html': (
        'Time and a Half Calculator UK: Overtime and Double Time',
        'Enter your hourly rate, basic hours and overtime hours at 1.5x or 2x to see weekly, monthly and yearly gross pay, checked against the National Living Wage.'),
    # 2026-12-25 batch (25): no-impression pages only — au/ca/nz/ph/sg/uk money and tax 'how much'; 'Calculator' kept where it is the top search (annual leave, WFH deduction, FHSS, GIC, NZ petrol, 50/30/20, UCAS, rent increase, interest rate)
    'au/annual-leave-calculator.html': (
        'Annual Leave Calculator Australia: How Much Have I Accrued?',
        'Work out annual leave accrued (4 weeks a year, 5 for shiftworkers), what it is worth with 17.5% loading, and the payout and tax when your job ends.'),
    'au/work-from-home-deduction-calculator.html': (
        'WFH Deduction Calculator 2025-26: ATO 70c Fixed Rate',
        'Work out your work from home deduction at the ATO fixed rate of 70c an hour, the tax it saves, the records you need and the 2026-27 $1,000 standard deduction.'),
    'au/capital-gains-tax-calculator.html': (
        'How Much Capital Gains Tax Will I Pay? Australia 2026-27',
        'Enter your taxable income, the gain, any losses and whether you held it 12+ months to see CGT on shares, crypto or property, with the long-held asset discount.'),
    'au/fhss-calculator.html': (
        'FHSS Calculator: How Much Can I Save for a First Home?',
        'Enter your salary and extra before-tax contributions (up to $15,000 a year counts) to see what FHSS could save for a first home, compared with a bank.'),
    'au/hourly-to-salary-calculator.html': (
        'Hourly Rate to Annual Salary: Australia 2026-27 Pay',
        'Turn an hourly rate into annual, monthly, fortnightly and weekly pay, then see take-home after tax and Medicare with super on top. Enter your rate and hours.'),
    'au/net-worth-calculator.html': (
        'What Is My Net Worth? Australia, With Super and HELP Debt',
        'Add up what you own, including super, and what you owe, including HELP debt, to see your net worth, home equity and debt-to-asset ratio, with worked examples.'),
    'ca/gic-calculator.html': (
        'GIC Calculator Canada 2026: How Much Interest Will I Earn?',
        'Enter your deposit, rate and term to see the interest your GIC earns, compound or simple, and the tax in a regular account vs a TFSA, with CDIC limits.'),
    'ca/luxury-tax-calculator.html': (
        'Luxury Tax Canada: How Much on a Car Over $100,000?',
        "Enter the price and your GST/HST rate to see Canada's luxury tax: the lesser of 10% of the price or 20% of the amount over $100,000, plus GST/HST on top."),
    'ca/marginal-tax-rate-calculator.html': (
        'What Is My Marginal Tax Rate? Canada 2026 by Province',
        'Enter taxable income and province to see your 2026 combined marginal and average tax rate, the rate on capital gains and the tax on your next $1,000 of income.'),
    'ca/net-worth-calculator.html': (
        'Net Worth by Age in Canada: How Do You Compare?',
        'Add up assets minus debts to see your net worth and debt-to-asset ratio, then compare it with Statistics Canada medians by age, family type and province.'),
    'ca/oas-clawback-calculator.html': (
        'OAS Clawback 2026: How Much Will I Repay Above $95,323?',
        'Enter your 2026 net income and monthly OAS to see how much the 15% recovery tax takes back above $95,323, and the income where OAS disappears.'),
    'ca/overtime-pay-calculator.html': (
        'Overtime Pay in Canada 2026: Time and a Half by Province',
        "Enter your hourly wage, hours and days worked to see overtime under your province's daily and weekly rules, including BC double time and NB and NL fixed rates."),
    'ca/self-employed-tax-calculator.html': (
        'Self-Employed Tax Canada 2026: How Much to Set Aside?',
        'Enter net self-employment income and province to see 2026 income tax and CPP, how much to put aside each month, CPP and CPP2 maximums and instalment dates.'),
    'ca/capital-gains-tax-calculator.html': (
        'Capital Gains Tax Ontario 2026: How Much Will I Pay?',
        'Enter your other income, the gain and the account type to see the tax on a capital gain in Ontario, with the inclusion rate, brackets and surtax.'),
    'ca/canada-groceries-essentials-benefit-calculator.html': (
        'Canada Groceries and Essentials Benefit: How Much Do I Get?',
        'Enter marital status, children under 19 and 2025 family net income to estimate your payments from July 2026 to June 2027 under the enhanced GST/HST credit.'),
    'ca/child-care-expense-deduction-calculator.html': (
        'Child Care Expense Deduction: How Much Can I Claim?',
        "Enter your child care costs, your children's ages and your income to see the deduction on line 21400 and the tax it saves in your province."),
    'nz/fuel-cost-calculator.html': (
        'Petrol Cost Calculator NZ: Trip Cost, Return and RUC',
        'Enter distance, L/100 km and price per litre to see the litres and cost of a one-way or return trip, cost per person and RUC for diesel cars and EVs.'),
    'ph/merit-scholarship-score-calculator.html': (
        'Bagong Pilipinas Merit Scholarship: Check Your BPMSP Score',
        "Enter your SHS GWA and parents' income to estimate your CHED ranking score (GWA × 70% + income × 30%, +10 for Special Equity Groups) and check eligibility."),
    'ph/sss-unemployment-benefit-calculator.html': (
        'SSS Unemployment Benefit 2026: How Much Will I Get?',
        'Check if you qualify for the SSS involuntary separation benefit and what you get: 50% of your average monthly salary credit for up to 2 months (RA 11199).'),
    'ph/estate-tax-calculator.html': (
        'Estate Tax Philippines: How Much Will the Estate Pay?',
        "Enter exclusive and conjugal property, deductions and the family home to compute estate tax on the net estate after the standard deduction and spouse's share."),
    'sg/retirement-savings-calculator.html': (
        'How Much Do I Need to Retire in Singapore? With CPF LIFE',
        'Enter your yearly spending, expected CPF LIFE payout and withdrawal rate (as in the 4% rule) to see the nest egg you need, with 2026 CPF retirement sums.'),
    'uk/50-30-20-budget-calculator.html': (
        '50/30/20 Budget Calculator UK: Split Your Take-Home Pay',
        'Enter your monthly take-home pay to split it into needs, wants and savings with the 50/30/20 rule, with UK salary examples and what to do if needs run over.'),
    'uk/ucas-points-calculator.html': (
        'UCAS Points Calculator 2027: A Levels, AS, EPQ, Highers',
        'Pick your grades to add up UCAS Tariff points for 2026 and 2027 entry: A levels, AS, EPQ, Scottish Highers, Advanced Highers and Grade 8 music.'),
    'en/money/rent-increase-calculator.html': (
        'Rent Increase Calculator: New Rent by Percentage and Cap',
        "Enter your current rent, deposit and the proposed increase in % to see the new rent and deposit, and check it against a legal cap such as Korea's 5%."),
    'en/money/interest-rate-calculator.html': (
        "Interest Rate Calculator: Find a Loan's Rate From Payments",
        'Enter the loan amount, monthly payment and number of payments to work out the interest rate a loan really carries.'),
    # 2026-12-24 batch (25): no-impression pages only — en/home and en/health how much/how long/how many; 'Calculator' kept where it is the top search (dog food, deck board, allowance, running pace, calories burned, barbell plate)
    'en/home/turkey-thaw-time-calculator.html': (
        'How Long to Thaw a Turkey? Fridge or Cold Water Time',
        "Enter your frozen turkey's weight and pick fridge or cold water thawing to see how long it needs, per USDA guidance. Cook it right after a cold-water thaw."),
    'en/home/roast-cooking-time-calculator.html': (
        'Roast Cooking Time per kg: Beef, Lamb, Pork, Chicken',
        'Enter the weight and pick beef, lamb, pork, chicken or turkey to see how long to roast it at about 180–190 °C (fan 160–170). Always check with a thermometer.'),
    'en/home/rice-water-ratio-calculator.html': (
        'Rice to Water Ratio: How Much Water for Your Rice?',
        'Enter the weight of raw rice and pick short grain, basmati, brown or rice cooker to see how much water to add, using volume ratios from 1 : 1 to 1 : 2.'),
    'en/home/dog-food-amount-calculator.html': (
        'Dog Food Calculator: How Much to Feed a Dog or Cat a Day',
        "Enter your pet's weight, life stage and the food's kcal per 100 g to see daily calories (RER × factor) and grams of food. Adjust to body condition; ask a vet."),
    'en/home/pet-cost-calculator.html': (
        'Cost of Owning a Dog or Cat per Year and per Month',
        'Enter food, vet and vaccines, insurance, grooming and other costs to see what your dog or cat costs a year and a month. Add one-off costs separately.'),
    'en/home/wine-bottles-party-calculator.html': (
        'How Much Wine and Beer for a Party? Bottles and Cans',
        'Enter guests who drink, hours and the wine share to see how many bottles of wine and cans of beer to buy, at 2 drinks in the first hour and 1 per hour after.'),
    'en/home/ev-home-charging-cost-calculator.html': (
        'Cost to Charge an EV at Home: per Charge and per 100 km',
        "Enter the kWh to add, charging efficiency, your price per kWh and the car's kWh/100 km to see what a home charge costs, the cost per 100 km and the range added."),
    'en/home/tumble-dryer-running-cost-calculator.html': (
        'Dryer Cost per Load: Tumble Dryer Running Cost per Month',
        "Enter your dryer's watts, hours per load, electricity price and loads per month to see the cost and kWh of one load and the monthly and yearly running cost."),
    'en/home/standby-power-cost-calculator.html': (
        'Vampire Power Cost: What Standby Devices Cost a Year',
        'Enter the total watts your devices draw on standby and your electricity price to see the kWh and money they use over a year of 8,760 hours.'),
    'en/home/printer-cost-per-page-calculator.html': (
        'Printer Cost per Page: Ink or Toner Plus Paper',
        'Enter the cartridge or toner price, its ISO page yield, the paper price and pages per month to see the cost per page and per month for your printer.'),
    'en/home/nappy-diaper-cost-calculator.html': (
        'Diaper Cost per Month: Nappies and Formula Budget',
        "Enter nappies per day and their price, plus formula per day, tin price and size, to see what nappies and formula cost a month. Check your formula's scoop size."),
    'en/home/wallpaper-calculator.html': (
        'How Many Rolls of Wallpaper Do I Need? With Pattern Repeat',
        'Enter the wall perimeter and height, roll width and length and the pattern repeat to see how many drops and rolls you need for a room.'),
    'en/home/fence-calculator.html': (
        'How Many Fence Posts Do I Need? Posts, Panels and Rails',
        'Enter the fence length, panel or bay width and rails per bay to see the posts, panels, rails and post concrete for a straight run, where posts = bays + 1.'),
    'en/home/deck-calculator.html': (
        'Deck Board Calculator: How Many Boards, Joists and Screws?',
        'Enter the deck size, board width and length, gap and joist spacing to see how many deck boards, joists and screws you need, with 5% waste added.'),
    'en/home/caulk-sealant-calculator.html': (
        'How Many Tubes of Caulk Do I Need for a Joint?',
        'Enter the joint length, width and depth and the cartridge size in mL to see how many caulk or sealant cartridges to buy, with 10% extra.'),
    'en/home/self-storage-cost-calculator.html': (
        'What Size Storage Unit Do I Need? Size and Monthly Cost',
        'Enter the rooms of furniture, the price per m² per month and how many months to see a suggested unit size (about 3.5 m² per room) and the total storage cost.'),
    'en/home/pocket-money-calculator.html': (
        'Allowance Calculator: Pocket Money Savings and Weeks to Goal',
        'Enter a weekly allowance, the share your child saves and a goal to see savings per month and weeks to the goal. A common guide: 1 unit a week per year of age.'),
    'en/home/water-heater-size-calculator.html': (
        'What Size Water Heater Do I Need? Litres and Heating Time',
        'Enter people, hot water per person per day, heater power in kW and the temperature rise to see daily hot water use, a suggested tank size and heat-up time.'),
    'en/home/cake-pan-size-converter.html': (
        'Cake Pan Size Conversion: Round to Square, Scale the Recipe',
        "Enter your recipe's round pan diameter and the new round or square pan to see what to multiply the ingredients by, based on the ratio of the two pans' areas."),
    'en/home/meat-doneness-temperature-guide.html': (
        'Meat Temperature Chart: Safe Internal Temperatures (USDA)',
        'Pick beef, pork, poultry, minced meat, fish or leftovers to see the USDA FSIS safe minimum internal temperature. Use a food thermometer, as colour can mislead.'),
    'en/health/running-pace-calculator.html': (
        'Running Pace Calculator: Pace per km and Mile From Time',
        'Enter a distance in km and your finish time to see your pace per kilometre and per mile and your speed. Pace = time ÷ distance; 1 mile = 1.609344 km.'),
    'en/health/pace-converter.html': (
        'Min/km to Min/mile Pace Converter, Plus km/h and mph',
        'Enter a pace in minutes and seconds per km to see minutes per mile, km/h, mph and 400 m lap time, for training plans, race results, watches and treadmills.'),
    'en/health/exercise-calories-met-calculator.html': (
        'Calories Burned Calculator: Exercise by MET and Minutes',
        'Pick walking, jogging, cycling, swimming, jump rope or another activity, enter your weight and minutes, and see calories burned from 2011 Compendium MET values.'),
    'en/health/barbell-plate-calculator.html': (
        'Barbell Plate Calculator: Which Plates on Each Side?',
        'Enter a target weight and the bar weight in kg or lb to see which plates to load on each side of the bar, heaviest first.'),
    'en/home/lawn-seed-turf-calculator.html': (
        'How Much Grass Seed Do I Need? Seed, Turf and Fertiliser',
        'Enter your lawn area in m², the seed rate, turf roll size and fertiliser rate to see how much grass seed, how many turf rolls and how much fertiliser to buy.'),
    # 2026-12-23 batch (25): no-impression pages only — en/money investing, tax and budgeting; 'Calculator' kept where it is the top search (DRIP, dividend growth, stock average, CAGR, liquidation price, margin call, gas fee, expense ratio, credit card rewards, savings goal, 403b, AMT, AGI, margin interest, sinking fund, home value)
    'en/money/drip-calculator.html': (
        'Dividend Reinvestment Calculator: DRIP Growth After Tax',
        'Enter your starting amount, yearly additions, yield, price growth and dividend tax rate to see how reinvested dividends grow your holding, in any currency.'),
    'en/money/dividend-growth-calculator.html': (
        'Dividend Growth Calculator: Future Payout and Yield on Cost',
        "Enter today's yearly dividend, its growth rate, what you paid and the years to see how much the payout could grow and what it yields on your original cost."),
    'en/money/real-return-calculator.html': (
        'Real Rate of Return: How Much Do You Earn After Inflation?',
        'Enter your nominal return, inflation and tax on gains to see your real return with the Fisher equation and how your purchasing power grows over the years.'),
    'en/money/average-cost-calculator.html': (
        'Stock Average Calculator: New Price After Averaging Down',
        "Enter the shares you hold, your average cost and a new buy to see your new average cost per share and where you stand at today's price. Works for coins too."),
    'en/money/cagr-calculator.html': (
        'CAGR Calculator: What Yearly Growth Rate Did You Get?',
        'Enter a starting value, an ending value and the number of years to get the compound annual growth rate, the one steady yearly rate that links the two.'),
    'en/money/crypto-liquidation-price-calculator.html': (
        'Liquidation Price Calculator: At What Price Am I Liquidated?',
        'Enter your entry price, leverage, long or short and the maintenance margin rate to find the price where an isolated crypto futures position is force-closed.'),
    'en/money/apr-to-apy-converter.html': (
        'APR vs APY: Convert Rates With Any Compounding',
        'Enter an APR or an APY and how often interest compounds, from yearly to daily, to turn one into the other for savings accounts, loans and crypto staking.'),
    'en/money/margin-call-calculator.html': (
        'Margin Call Calculator: How Far Can Prices Fall?',
        'Enter your shares, margin loan and required maintenance ratio (collateral ÷ loan) to see your ratio, the call line and how far prices can drop before a call.'),
    'en/money/crypto-gas-fee-calculator.html': (
        'Gas Fee Calculator: Gwei to USD Cost of an ETH Transfer',
        'Enter gas used, the gas price in gwei and the ETH price to see what a transaction costs in your currency and what share of the amount you send goes to the fee.'),
    'en/money/backdoor-roth-tax-calculator.html': (
        'Backdoor Roth Pro Rata Rule: How Much Tax in 2027?',
        'Enter your non-deductible basis, other pre-tax IRA balances on December 31, the amount converted and your tax rate to see how much of the conversion is taxed.'),
    'en/money/expense-ratio-calculator.html': (
        'Expense Ratio Calculator: How Much Do Fund Fees Cost You?',
        "Enter a starting amount, monthly contributions, the return and two funds' expense ratios to compare how much each fee takes from your balance over time."),
    'en/money/buying-power-calculator.html': (
        'Buying Power of the Dollar: What Is Past Money Worth Now?',
        "Enter an amount and the CPI of two years to see what a past sum would buy today, or what today's money was worth then. Defaults use US CPI-U, 2000 and 2024."),
    'en/money/disposable-income-calculator.html': (
        'Disposable Income: How Much Is Left After Tax?',
        'Enter gross monthly income, your average income tax rate and social insurance contributions to see what is left of your pay after compulsory deductions.'),
    'en/money/cash-back-calculator.html': (
        'Credit Card Rewards Calculator: How Much Cash Back a Year?',
        'Enter monthly spending and cash back rates by category, with a spending cap, annual fee and sign-up bonus, to see the net rewards a card pays you each year.'),
    'en/money/future-salary-calculator.html': (
        'Future Salary With Raises and Inflation: What Will I Earn?',
        "Enter your yearly salary, expected raise, years from now and inflation to see your future pay and what it is worth in today's money."),
    'en/money/dream-savings-calculator.html': (
        'Savings Goal Calculator: How Much to Save per Month?',
        'Enter what your goal costs today, the years until you want it, savings you have, the return and inflation to find the monthly amount that gets you there.'),
    'en/money/403b-calculator.html': (
        '403b Calculator 2027: Max Contribution and Catch-Up',
        'Check your 2027 or 2026 403(b) limit with the age catch-up and the 15-year service catch-up, then see how your contributions could grow. Enter your pay and age.'),
    'en/money/amt-calculator.html': (
        'AMT Calculator 2027: Will I Owe Alternative Minimum Tax?',
        'Enter filing status, taxable income and AMT adjustments such as exercised ISOs to estimate AMT with the 2027 or 2026 exemption, phase-out and 26%/28% rates.'),
    'en/money/adjusted-gross-income-calculator.html': (
        'AGI Calculator: Adjusted Gross Income for Form 1040',
        'Enter wages, interest, capital gains, business profit and other income, then subtract adjustments to get adjusted gross income, the figure on Form 1040 line 11.'),
    'en/money/illinois-tax-calculator.html': (
        'Illinois Income Tax 2026: How Much per Paycheck?',
        'Enter your Illinois base income, exemptions and pay frequency to estimate the flat state income tax for the year and per paycheck after the exemption.'),
    'en/money/margin-interest-calculator.html': (
        'Margin Interest Calculator: What Does My Margin Loan Cost?',
        'Enter your margin balance, the yearly rate and the days borrowed to see the interest per day, for the period and per year, on an Actual/360 or Actual/365 basis.'),
    'en/money/sinking-fund-calculator.html': (
        'Sinking Fund Calculator: Payment to Reach a Future Cost',
        'Enter the amount you need, the years until then, the interest the fund earns and how often you deposit to find the regular payment that reaches the target.'),
    'en/money/back-to-school-calculator.html': (
        'Back to School Shopping List: Cost per Child vs Budget',
        'Type your list as item, quantity and price to add up the back to school cost per child and for all your children, and see how much budget is left or over.'),
    'en/money/credit-card-minimum-spend-calculator.html': (
        'Credit Card Minimum Spend: How Much More to Spend?',
        'Enter the spending a card benefit needs, what already counts, the benefit and the annual fee to see how much more to spend and the effective discount you get.'),
    'en/money/home-value-calculator.html': (
        'Home Value Calculator: Estimate What Your House Is Worth',
        'Grow what you paid by a yearly appreciation rate or a house price index to estimate value today, plus your equity and loan-to-value if you still owe a mortgage.'),
    # 2026-12-22 batch (25): no-impression pages only — money 14, health 11; 'Calculator' kept only for macro, pack years and sweat rate, where it is the main search
    'en/money/401k-match-calculator.html': (
        '401k Match 2027: How Much Free Money Are You Missing?',
        "Enter your salary, contribution and your employer's match formula to see the match you get, any match you leave on the table and how it grows, with 2027 limits."),
    'en/money/fire-number-calculator.html': (
        'FIRE Number: How Much Do I Need to Retire Early?',
        'Enter your yearly spending, savings and expected return to see the nest egg you need at a 4% or 3.5% safe withdrawal rate, in any currency.'),
    'en/money/emergency-fund-calculator.html': (
        'How Much Emergency Fund Do I Need? See How Long It Lasts',
        'Enter your essential monthly costs, savings and other income to see how many months your money would last if your pay stopped, against a 3 to 6 month target.'),
    'en/money/cost-of-having-a-baby-calculator.html': (
        'Cost of Having a Baby: How Much From Birth to 18?',
        'Enter what you pay for the birth after insurance and your spending level to estimate the cost of a baby and of raising a child up to the age you choose.'),
    'en/money/wedding-budget-calculator.html': (
        'How Much Does a Wedding Cost? Your Cost per Guest',
        'Enter your guest count, catering per plate, venue and other costs to see the total, the cost per guest and how much gifts may offset it.'),
    'en/money/payday-loan-calculator.html': (
        'Payday Loan APR: How Much Does It Really Cost?',
        'Enter the amount, the fee per 100 borrowed and the term to turn the fee into an annual rate and see the total cost, including each time the loan is rolled over.'),
    'en/money/lease-mileage-calculator.html': (
        'Lease Mileage Overage: How Much Will You Owe?',
        'Enter your yearly allowance, lease term and distance driven so far to project your mileage at turn-in and the excess charge for going over, in miles or km.'),
    'en/money/car-refinance-calculator.html': (
        'Should I Refinance My Car? Savings After Fees',
        'Enter your payoff amount, current rate, months left and the new rate and term to compare payments and see whether refinancing saves money after fees.'),
    'en/money/budget-calculator.html': (
        '50/30/20 Budget: How Much for Needs, Wants, Savings?',
        "Enter your take-home pay and monthly costs to see what's left each month and how your spending and saving line up with the 50/30/20 guideline."),
    'en/money/california-tax-calculator.html': (
        'California Tax Brackets 2026: How Much Will You Owe?',
        'Enter your California AGI, filing status and deductions to estimate your 2026 state income tax, with brackets for single, joint and head of household filers.'),
    'en/money/loss-recovery-calculator.html': (
        'Stock Down? How Much Gain You Need to Break Even',
        'Enter your loss in percent to see the gain needed to get back to even, and how many years the recovery would take at your expected annual return.'),
    'en/money/rule-of-72-calculator.html': (
        'Rule of 72: How Long to Double Your Money?',
        'Enter an annual return to estimate how many years money takes to double, triple or quadruple, using the rules of 72, 114 and 144.'),
    'en/money/52-week-savings-challenge-calculator.html': (
        '52 Week Savings Challenge: Chart and Running Total',
        'Pick your weekly step to see every deposit and the running total for all 52 weeks, increasing or reverse, and how much you have saved so far.'),
    'en/money/credit-utilization-calculator.html': (
        'What Is My Credit Utilization? Overall and per Card',
        'Enter each card as balance / limit to see your overall and highest single-card utilization, your available credit and how much to pay down to reach a target.'),
    'en/health/macro-calculator.html': (
        'Macro Calculator: How Many Grams of Protein, Carbs, Fat?',
        'Enter your daily calories and pick a split such as 4:4:2, 5:3:2, keto, low-fat or zone 40:30:30 to see grams of protein, carbs and fat per day.'),
    'en/health/pregnancy-weight-gain-calculator.html': (
        'How Much Weight Should I Gain During Pregnancy?',
        'Enter your height, weight before pregnancy, weight now and week to compare your gain with the IOM range for your BMI, for one baby or twins.'),
    'en/health/caffeine-dose-calculator.html': (
        'How Much Caffeine Is Too Much? What Is Left at Bedtime',
        'Enter your weight, the caffeine you had and the hours until bed to see how much is still in your body at bedtime and how it compares with the adult daily limit.'),
    'en/health/alcohol-unit-calculator.html': (
        'Alcohol Units per Week: How Many Do You Drink?',
        'Enter up to three kinds of drink with their size and strength to add up your weekly UK alcohol units and compare them with the 14-unit guideline.'),
    'en/health/sodium-salt-converter.html': (
        'Sodium to Salt: Convert mg of Sodium to Grams of Salt',
        'Enter sodium in mg from a food label to see the same amount as grams of table salt and as a share of the WHO daily sodium limit.'),
    'en/health/hba1c-glucose-converter.html': (
        'A1c to Average Glucose: What Does Your A1c Mean?',
        'Enter your HbA1c in percent to see estimated average glucose in mg/dL and mmol/L, the IFCC value in mmol/mol and the ADA category it falls in.'),
    'en/health/lean-bulk-calorie-calculator.html': (
        'Lean Bulk Calories: How Much Surplus per Day?',
        'Enter your sex, age, weight, height and activity to see your maintenance calories plus the surplus you choose, a rough monthly weight gain and a protein range.'),
    'en/health/omega-3-calculator.html': (
        'How Much Omega-3 per Day? EPA and DHA From Fish',
        'Enter your weekly fatty fish servings and fish-oil capsules to see your average daily EPA + DHA and how it compares with the usual adult target.'),
    'en/health/vitamin-c-intake-calculator.html': (
        'How Much Vitamin C per Day? RDA and Upper Limit',
        'Enter your sex, whether you smoke and your daily intake to see your vitamin C RDA and how your intake compares with the tolerable upper limit.'),
    'en/health/pack-years-calculator.html': (
        'Pack Years Calculator: How Much Have You Smoked?',
        'Enter cigarettes per day and years smoked to see your pack-years, the measure doctors record for lifetime smoking. For information only, not a diagnosis.'),
    'en/health/sweat-rate-calculator.html': (
        'Sweat Rate Calculator: How Much to Drink After Exercise',
        'Enter your weight before and after a session, what you drank and how long it lasted to see your sweat rate per hour, weight lost and how much to drink after.'),
    # 2026-12-21 batch (25): no-impression pages only — money 14, health 9, us 1, ca 1; 'Calculator' kept only for period and BAC, where it is the main search
    'en/money/net-to-gross-calculator.html': (
        'Net to Gross Pay: What Salary Do You Need?',
        'Enter the take-home pay you want to find the gross salary behind it, using 2026 US federal tax, Social Security, Medicare and your state rate, or one flat rate.'),
    'en/money/annual-income-calculator.html': (
        'How Much Do I Make a Year? Hourly to Yearly Pay',
        'Enter hourly, daily, weekly, biweekly or monthly pay with your hours and paid weeks to see your yearly income before tax and every other pay period.'),
    'en/money/prorated-rent-calculator.html': (
        'Prorated Rent: How Much for a Partial Month?',
        'Enter the monthly rent and your move-in or move-out date to see the daily rate and what you owe, by actual days, a 365-day year or a 30-day month.'),
    'en/money/lottery-tax-calculator.html': (
        'Lottery After Taxes 2027: How Much Do You Keep?',
        'Enter your prize, other income and state rate to see the federal tax, the 24% withheld on prizes over $5,000 and what you may still owe when you file.'),
    'en/money/401k-early-withdrawal-calculator.html': (
        '401k Early Withdrawal Penalty: How Much You Lose',
        'Enter the amount and your federal and state tax rates to see the penalty, the tax and what is left of an early 401(k) withdrawal, with or without an exception.'),
    'en/money/28-36-rule-calculator.html': (
        'How Much House Can I Afford? The 28/36 Rule',
        'Enter your monthly income, debts and mortgage rate to see the highest housing payment under both tests and the loan amount it could support.'),
    'en/money/down-payment-calculator.html': (
        'How Much Down Payment for a House? Cash to Close',
        'Enter the home price, down payment %, closing costs and savings to see the cash you need, your loan size and how many months it takes to save the rest.'),
    'en/money/rent-split-calculator.html': (
        'How to Split Rent: By Income, Room Size or Equally',
        "Enter the rent, shared bills and each roommate's room size or income to see what up to four people pay under an equal, by-room, by-income or mixed split."),
    'en/money/fha-loan-calculator.html': (
        'FHA Mortgage Insurance 2026: How Much Is MIP per Month?',
        'Enter the home price, down payment and rate to see your FHA payment with upfront and monthly MIP. Includes the 2026 MIP chart and loan limits.'),
    'en/money/va-loan-calculator.html': (
        'VA Funding Fee: How Much Will You Pay?',
        'Choose the loan type, first or later use and down payment to see your VA funding fee, then the monthly payment with the fee financed or paid at closing.'),
    'en/money/silver-melt-value-calculator.html': (
        'Silver Melt Value: How Much Is Your Silver Worth?',
        'Enter weight, purity (925 sterling, 900 coin, 999 fine) and the spot price to see the melt value and what a buyer paying a set share might offer.'),
    'en/money/us-income-percentile-calculator.html': (
        'Household Income Percentile: Where Do You Rank in the US?',
        'Enter your household income and age group to see your percentile, which fifth you fall in and how you compare with the median, using 2024 Census data.'),
    'en/money/money-factor-calculator.html': (
        'Money Factor to APR: What Is Your Lease Rate?',
        'Enter a lease money factor to get the APR, or go the other way. Add cap cost, residual and term to see the monthly rent charge and base payment.'),
    'en/money/net-worth-calculator.html': (
        'What Is My Net Worth? Add Assets, Subtract Debts',
        'Enter your home, car, savings, investments, mortgage and other debts to see your net worth, home equity and net worth without your home.'),
    'en/health/tdee-calculator.html': (
        'How Many Calories Do I Burn a Day? TDEE by Activity',
        'Enter sex, age, weight, height and activity level to estimate the calories you burn in a day (TDEE), based on the Mifflin-St Jeor equation.'),
    'en/health/weight-loss-calorie-calculator.html': (
        'Calorie Deficit: How Many Calories to Lose Weight?',
        'Enter your details, activity and weekly goal to see your daily burn, the deficit it takes and a calorie target that never drops below a set minimum.'),
    'en/health/period-calculator.html': (
        'Period Calculator: When Is My Next Period?',
        'Enter the first day of your last period and your cycle length to see your next two periods, likely ovulation day, fertile window and cycle day today.'),
    'en/health/bac-calculator.html': (
        'BAC Calculator: What Is My Blood Alcohol Level?',
        'Enter your drinks, body weight and hours since the first one for a rough BAC and how long it may take to clear. Never use it to decide whether to drive.'),
    'en/health/steps-to-calories-calculator.html': (
        '10,000 Steps: How Many Calories Do You Burn?',
        'Enter your steps, weight, step length and walking speed to see the calories your walk burns and how that compares with a food you have in mind.'),
    'en/health/blood-pressure-category-calculator.html': (
        'Blood Pressure Chart: Is My Reading High or Normal?',
        'Enter systolic and diastolic to see your category on both the US (ACC/AHA) and European (ESC 2024) charts. The same reading can differ. Not a diagnosis.'),
    'en/health/ideal-weight-calculator.html': (
        'How Much Should I Weigh? Ideal Weight by Height',
        'Enter your height and sex to compare ideal weight formulas side by side, including Devine, Robinson, Miller, Hamwi, Broca and Lorentz.'),
    'en/health/creatine-dose-calculator.html': (
        'How Much Creatine per Day? Dose by Body Weight',
        'Enter your weight to see a loading dose, the daily maintenance dose and how long loading lasts, plus the option to skip loading.'),
    'en/health/blood-type-calculator.html': (
        'Baby Blood Type from Parents: A, B, AB or O?',
        "Pick both parents' ABO and Rh types to see which blood types their child could have and how likely each one is."),
    'us/debt-to-income-calculator.html': (
        'Debt-to-Income Ratio 2026: Is Your DTI Too High?',
        'Enter income, housing payment and other debts to get your front-end and back-end DTI, then compare it with Fannie Mae, FHA, VA and USDA limits.'),
    'ca/hourly-to-salary-calculator.html': (
        'Hourly to Salary in Canada: How Much a Year After Tax?',
        'Enter your hourly wage, hours and province to see yearly, monthly, biweekly and weekly pay, take-home after tax and the local minimum wage.'),
    # 2026-12-20 batch (25): no-impression pages only — money 20, health 5; 'Calculator' kept where it is the main search (apr, ltv, 401k, balloon, bridge, recast, coast fire, annuity, interest-only, hsa, stamp duty, stock split)
    'en/money/biweekly-mortgage-calculator.html': (
        'Biweekly Mortgage Payments: How Much Do You Save?',
        'Enter loan amount, rate and term to compare biweekly with monthly payments: the payment every 2 weeks, interest saved and how much sooner the loan is paid off.'),
    'en/money/balloon-loan-calculator.html': (
        'Balloon Payment Calculator: Monthly Payment & Total Interest',
        'Enter loan amount, rate, term and balloon to see the monthly payment, total interest and the payment you would have without a balloon.'),
    'en/money/bridge-loan-calculator.html': (
        'Bridge Loan Calculator: Interest, Fees & Total Cost',
        'Enter the bridge loan amount, rate, months until repaid and fees to see the total cost and all-in yearly rate, with interest paid monthly or rolled up.'),
    'en/money/apr-calculator.html': (
        'APR Calculator: Your Real Rate With Loan Fees',
        'Enter the loan amount, interest rate, term and upfront fees to get the APR, the one yearly rate that folds the fees in, so you can compare loan offers fairly.'),
    'en/money/mortgage-recast-calculator.html': (
        'Mortgage Recast Calculator: New Payment After a Lump Sum',
        'Enter your loan, payments already made, lump sum and recast fee to see the new payment, the monthly saving and the interest saved after the fee.'),
    'en/money/ltv-calculator.html': (
        'LTV Calculator: Loan-to-Value Ratio for a Mortgage',
        'Enter the property value and loan amount to get your loan-to-value ratio, and set a target or maximum LTV to see how your loan compares. Works in any currency.'),
    'en/money/cash-advance-fee-calculator.html': (
        'Cash Advance Fee: What a Credit Card Cash Advance Costs',
        'Enter the amount, fee %, minimum fee, cash advance APR and days until repaid to see the total cost of taking cash from your credit card.'),
    'en/money/mortgage-points-calculator.html': (
        'Are Mortgage Points Worth It? Break-Even Months',
        'Enter loan, rate, term, points bought and rate cut per point to see the upfront cost, monthly saving and how many months until the points pay off.'),
    'en/money/debt-consolidation-calculator.html': (
        'Should I Consolidate My Debt? Savings With One Loan',
        "Enter up to three debts with balance, APR and payment, then the new loan's APR, term and fee, to see whether one consolidation loan actually saves you money."),
    'en/money/interest-only-loan-calculator.html': (
        'Interest-Only Mortgage Calculator: Payment & Total Cost',
        'Enter loan amount, rate and term to see the monthly interest-only payment and total interest, compared with an amortizing loan of the same size.'),
    'en/money/coast-fire-calculator.html': (
        'Coast FIRE Calculator: Can You Stop Saving Now?',
        'Enter your age, retirement age, spending, savings and expected return to find your Coast FIRE number and how far you are from it.'),
    'en/money/annuity-payout-calculator.html': (
        'Annuity Payout Calculator: How Much Per Month?',
        'Enter the premium, annuity rate and payout years to see the monthly payment an immediate annuity can support, level or growing each year.'),
    'en/money/retirement-healthcare-cost-calculator.html': (
        'Healthcare Costs in Retirement: How Much to Save?',
        "Enter today's yearly healthcare cost, medical inflation, years to retirement and years retired to estimate the total you'll need, plus a long-term care reserve."),
    'en/money/dca-vs-lump-sum-calculator.html': (
        'Dollar Cost Averaging vs Lump Sum: Which Ends Higher?',
        'Enter the amount, months to spread it over, expected return and holding horizon to compare investing all at once with dollar-cost averaging (DCA).'),
    'en/money/stock-split-calculator.html': (
        'Stock Split Calculator: Shares & Cost After a Split',
        'Enter shares held, average cost and the split ratio to see your new share count and cost per share after a split or reverse split.'),
    'us/401k-calculator.html': (
        '401k Calculator: How Much Will My 401(k) Be Worth?',
        'Project your 401(k) balance at retirement with your contributions, employer match and raises, check the 2026 limits, and compare Roth with Traditional.'),
    'us/fire-calculator.html': (
        'FIRE Number: How Much to Retire Early & How Soon',
        'Enter yearly spending, money invested and yearly savings to see your FIRE number and years until you can retire early, with Coast, Lean and Fat FIRE targets.'),
    'us/hsa-calculator.html': (
        'HSA Calculator 2026: Contribution Limit & Tax Saved',
        'Check your HSA limit for self-only or family coverage, estimate federal, FICA and state tax saved, and see how the account can grow over time.'),
    'us/dividend-tax-calculator.html': (
        'Qualified Dividend Tax Rate 2026: How Much Do You Owe?',
        'Enter wages and dividends to see federal, NIIT and state tax on your 2026 dividends, and how qualified dividends at 0%/15%/20% compare with ordinary ones.'),
    'uk/stamp-duty-calculator.html': (
        'Stamp Duty Calculator: How Much Will I Pay? (England)',
        'Enter the price to work out SDLT on a home in England or Northern Ireland, with first-time buyer relief and the surcharge on additional properties.'),
    'en/health/steps-to-distance-calculator.html': (
        'Steps to Distance: How Far Is 10,000 Steps for You?',
        'Enter sex, height, weight and steps to turn a step count into walking distance from your stride length, plus the calories you burned.'),
    'en/health/running-calorie-calculator.html': (
        'Calories Burned Running: How Many per km?',
        'Enter your weight and distance to estimate the calories you burn running, with the cost of walking the same distance for comparison.'),
    'en/health/max-heart-rate-calculator.html': (
        'Max Heart Rate by Age: 5 Formulas Compared',
        'Enter your age to see your estimated maximum heart rate from five well-known formulas side by side, and how much they disagree.'),
    'en/health/net-carbs-calculator.html': (
        'How to Calculate Net Carbs: Fibre & Sugar Alcohols',
        'Enter total carbs, fibre and sugar alcohols from the label to get net carbs, subtracting sugar alcohols fully or only half (maltitol and similar).'),
    'en/health/vitamin-d-converter.html': (
        'Vitamin D IU to mcg: Convert & Compare to the RDA',
        'Enter a vitamin D dose in IU to convert it to micrograms and see how it compares with the adult RDA and the tolerable upper limit.'),
    # 2026-12-19: en/home/ hub (4 impr, pos 2.5) lists calculators, so 'Calculators' stays
    'en/home/index.html': (
        'Home Calculators: Paint, Tiles, Flooring & Bills',
        'Browse 355 free home calculators: paint, tiles, flooring, concrete, insulation, solar, appliance running costs, household bills, cooking and baking.'),
    # 2026-12-14: 'RCRI calculator' itself is the main search (clinical score, like MELD) -> keep Calculator
    'en/health/rcri-calculator.html': (
        'RCRI Calculator: Lee Cardiac Risk Score Before Surgery',
        'Tick the risk factors that apply to get the Lee Revised Cardiac Risk Index (RCRI) score before non-cardiac surgery. A guide to discuss with your doctor.'),
    'en/home/tv-series-duration-calculator.html': (
        'How Long to Binge a Whole Show? Finish Date',
        "Enter episodes and runtime to see total watch time and the date you'll finish. Skip intros, watch at 1.25x-2x and set your hours per day."),
    'en/science/cell-doubling-time-calculator.html': (
        'Cell Doubling Time Calculator with Growth Rate',
        'Enter start and end cell counts and the time between them to get doubling time and growth rate per hour, with the formula and a worked example.'),
    'en/money/balance-transfer-calculator.html': (
        'Is a 0% Balance Transfer Worth It? Savings by Month',
        'See how much a 0% intro APR card saves after the transfer fee, month by month. Enter your balance, APR and monthly payment to compare.'),
    'en/home/reading-challenge-calculator.html': (
        'Pages a Day to Hit Your Reading Goal',
        "Enter your yearly book goal and how far you've got to see the pages a day you need and whether you're on track to finish by Dec 31."),
    'en/math/slope-calculator.html': (
        'Slope Calculator with Steps and Graph',
        'Enter two points to get the slope, y = mx + b, angle and grade % with every step shown and a graph, so you can check your own work.'),
    'en/travel-budget-calculator.html': (
        'How Much Will My Trip Cost? Budget by City',
        'Pick a city and travel style to pre-fill flights, hotel, food and transport, then change any line to see your own total trip budget.'),
    'es/calculadora-jubilacion.html': (
        '¿Cuánto Cobraré de Jubilación? Cálculo 2026-2027',
        'Pon tus años cotizados y tu base y mira tu pensión al momento: del 50 % con 15 años al 100 % con 36,5-37 años. Tope 2026: 3.359,60 €.'),
    'en/health/meld-score-calculator.html': (
        'MELD-Na Score Calculator with Formula Steps',
        'Enter bilirubin, INR, creatinine and sodium to get MELD and MELD-Na, with the dialysis rule and each step of the formula shown. Not medical advice.'),
    'en/home/reading-speed-calculator.html': (
        'Reading Speed Test: What Is Your WPM?',
        'Time yourself on a passage to get your words per minute, see how you compare with the adult average, and how long your book will take.'),
    'us/bonus-tax-calculator.html': (
        'Bonus After Tax 2026: What You Take Home',
        'Bonuses are withheld at 22% federal plus 7.65% FICA and state tax. Enter your bonus and state tax rate to see what lands in your account.'),
    'en/home/drive-time-calculator.html': (
        'How Long Is the Drive? Drive Time and Arrival',
        "Enter distance, average speed and departure time to see your total driving time and when you'll arrive, with breaks included."),
    'en/home/time-calculator.html': (
        'Time Calculator: Add or Subtract Hours and Minutes',
        'Add or subtract hours, minutes and seconds, or find the time 30 minutes after 5:48. Shows the answer in decimal hours too.'),
    # 2026-12-12 batch
    'en/science/electronegativity-calculator.html': (
        'Electronegativity Difference: Polar or Ionic Bond?',
        'Pick two elements to see their Pauling electronegativity, the difference between them and whether the bond is nonpolar, polar covalent or ionic.'),
    'en/math/subset-calculator.html': (
        'Subset Calculator: Is A ⊆ B and How Many Subsets?',
        'Check whether A is a subset or proper subset of B, see which elements are missing, and count subsets: 2ⁿ in total, 2ⁿ − 1 proper and C(n, k) with k elements.'),
    'pt/calculadora-nota-de-candidatura.html': (
        'Como se calcula a nota de candidatura? Simulador',
        'Junte a média do secundário, as provas de ingresso e os pesos do curso e veja a sua nota de candidatura ao Concurso Nacional de Acesso.'),
    'en/math/ratios-of-directed-line-segments-calculator.html': (
        'Directed Line Segment Ratio: Point That Divides AB',
        'Enter points A and B and a ratio m:n to find the point P that splits AB, between A and B or on the line beyond the segment.'),
    'en/science/shockley-diode-calculator.html': (
        'Diode Current from Voltage: Shockley Equation',
        'Find the current through a diode at a given voltage, or the voltage for a given current, with I = Is(e^(V/nVT) − 1). Enter your own diode values.'),
    'en/money/car-depreciation-calculator.html': (
        'Car Depreciation Calculator: Value by Age',
        'See what a car is worth as it ages, using the Korean depreciation schedule or a yearly rate of your own. Enter its price when new.'),
    'en/math/tensor-product-calculator.html': (
        'Tensor Product of Two Matrices (Kronecker A ⊗ B)',
        'Multiply A ⊗ B and see the full block matrix. Enter your own matrices; a vector can be entered as a one-column matrix.'),
    'en/science/planet-equilibrium-temperature-calculator.html': (
        'Planet Equilibrium Temperature: Starlight and Albedo',
        "Estimate a planet's temperature from the starlight it gets and its albedo, without a greenhouse effect. Enter your own planet's values."),
    'en/math/proportion-confidence-interval-calculator.html': (
        'Confidence Interval for a Proportion: Wald vs Wilson',
        'Enter your successes and sample size to compare Wald and Wilson intervals for a survey or test result. Wilson holds up better for small samples.'),
    'en/science/bulk-modulus-calculator.html': (
        'Bulk Modulus K = −Δp ÷ (ΔV/V₀) and Compressibility',
        'Find how strongly a material resists uniform compression, and its compressibility. Enter the pressure change and the volume before and after.'),
    'cl/sueldo-liquido.html': (
        '¿Cuánto es mi sueldo líquido? Chile 2026',
        'Pon tu sueldo imponible y mira cuánto te queda en mano tras AFP, salud, seguro de cesantía e impuesto único de segunda categoría.'),
    'en/biz/crowdfunding-net-calculator.html': (
        'How Much Do You Keep from Kickstarter After Fees?',
        'Estimate what a crowdfunding campaign leaves you after failed payments, platform and processing fees and reward costs. Enter the amount pledged.'),
    'en/sports/race-pace-split-calculator.html': (
        'Race Splits for Your Goal Time: Even Pace by km',
        'Enter the distance and your target time to get even-pace split times at each checkpoint for running, cycling or swimming.'),
    'en/math/collatz-conjecture-calculator.html': (
        'Collatz Conjecture 3n + 1: Steps for Any Number',
        'Follow the 3n + 1 sequence from any starting number and see how many steps it takes to reach 1 and the highest value along the way.'),
    'en/math/least-to-greatest-calculator.html': (
        'Least to Greatest: Order Numbers and Fractions',
        'Paste whole numbers, decimals, negatives and fractions to put them in order from least to greatest, with the median, range and sum.'),
    'en/money/post-judgment-interest-calculator.html': (
        'Post-Judgment Interest on a Federal Judgment (§ 1961)',
        'Estimate the interest on a US federal money judgment from the day it is entered, accrued daily and compounded yearly. Enter the amount and dates.'),
    'en/convert/natural-gas-converter.html': (
        'CCF to Therms, m³ to kWh: Natural Gas Units',
        'Convert a natural gas volume in m³, ft³, CCF or MCF into energy in MJ, kWh, therms or MMBtu. Enter your own amount from the bill.'),
    'en/home/english-learning-time-calculator.html': (
        'How Long to Learn English? Hours to B1, B2, C1',
        'Estimate the guided learning hours you need to reach the next CEFR level from where you are now. Enter your current level to see it.'),
    'en/tech/wifi-signal-strength-calculator.html': (
        'Is My Wi-Fi Signal Strength Good? dBm and SNR',
        'Enter your signal and noise floor in dBm to get the SNR and a plain quality rating. Common guidance: −67 dBm or better for calls and streaming.'),
    'en/biz/net-revenue-retention-calculator.html': (
        'Net Revenue Retention (NRR): Expansion vs Churn',
        'See whether existing customers grow or shrink your revenue after expansion, contraction and churn. Enter your own starting figures.'),
    'en/money/appreciation-calculator.html': (
        'How Much Will My House Be Worth? Home Appreciation',
        'See what a home or other asset could be worth after a number of years at a yearly appreciation rate. Enter your own value and rate.'),
    'en/science/barometric-altitude-calculator.html': (
        'Altitude from Air Pressure (Standard Atmosphere)',
        'Convert a pressure reading to altitude, or altitude to pressure, using the International Standard Atmosphere for the lower atmosphere.'),
    'es/loteria-navidad/segundo-premio-loteria-navidad-cuanto-queda.html': (
        '¿Cuánto queda del segundo premio de la Lotería de Navidad?',
        'Elige el premio y lo que has jugado y mira cuánto se queda Hacienda y cuánto cobras, por décimo, participación o varios décimos.'),
    'en/science/habitable-zone-calculator.html': (
        'Habitable Zone of a Star: Inner and Outer Edges',
        "Estimate the inner and outer edges of a star's habitable zone from its luminosity. Enter your own star's value."),
    'en/biz/markdown-calculator.html': (
        'Retail Markdown: Sale Price and Margin Impact',
        'See the sale price after a retail markdown and how much of your margin it takes. Enter your price, unit cost and markdown %.'),
    'en/sports/rounds-per-minute-calculator.html': (
        'RPM to DPS: Fire Rate and Time Between Shots',
        "Turn a game weapon's rounds per minute into the time between shots and damage per second. Enter your own fire rate and damage."),
    'en/math/lagrange-error-bound-calculator.html': (
        'Lagrange Error Bound Calculator for Taylor Series',
        'Estimate how far a Taylor polynomial can be from the true value, with the remainder bound worked out step by step. Enter your own function and degree.'),
    'en/money/yield-to-call-calculator.html': (
        'Yield to Call vs Yield to Worst: Callable Bond',
        'Compare yield to call, yield to maturity and yield to worst for a callable bond. Enter the price, coupon and call terms.'),
    'en/tech/f-beta-score-calculator.html': (
        'F-beta Score (F1, F2, F0.5) from Precision and Recall',
        'Enter precision, recall and β to get the F-beta score. β = 1 gives F1, β = 2 weights recall more and β = 0.5 weights precision more.'),
    'en/home/graduation-year-calculator.html': (
        'What Year Will I Graduate? By Current Grade',
        'Find the year you will finish school or university from the grade you are in now. Enter your current grade to see it.'),
    'en/convert/mach-converter.html': (
        'Mach to mph and km/h: How Fast Is Mach 1?',
        'Turn a Mach number into mph, km/h and ft/s. Type a value to see each speed.'),
    'en/math/bonferroni-correction-calculator.html': (
        'Bonferroni Correction: Adjusted Alpha and p-Values',
        'Adjust your significance level and p-values when you run several tests at once. Enter the number of tests and your p-values.'),
    'en/science/modulation-calculator.html': (
        "AM Modulation Index and FM Bandwidth (Carson's Rule)",
        'Find AM modulation depth, FM modulation index and Carson bandwidth from your signal values. Enter your own numbers.'),
    'en/biz/debt-service-coverage-ratio-calculator.html': (
        'DSCR Calculator: How Big a Loan Can Income Cover?',
        'Work out your debt service coverage ratio and the largest loan your net operating income supports. Enter your income and loan terms.'),
    'en/health/refeed-day-calculator.html': (
        'Refeed Day: How Many Carbs at Maintenance?',
        'Enter your weight, maintenance calories (TDEE) and protein and fat per kg to see the grams of carbohydrate for a refeed day.'),
    'en/home/emergency-food-supply-calculator.html': (
        'How Much Emergency Food and Water to Store?',
        'Work out how much food and water to stock for your household and the number of days you choose. Enter your household size.'),
    'en/math/mean-absolute-deviation-calculator.html': (
        'Mean Absolute Deviation (MAD) of a Data Set',
        'Paste your numbers to get the mean absolute deviation, MAD = Σ|x − x̄| ÷ n, the average distance of the values from their mean.'),
    'en/money/company-average-salary-comparison-calculator.html': (
        'Samsung, SK hynix Average Salary: How Does Yours Compare?',
        'See how your pay compares with the average salary reported by Samsung, SK hynix, Hyundai, NAVER and other listed Korean firms. Enter your salary.'),
    'en/science/magnetic-declination-calculator.html': (
        'Magnetic Declination for My Location (WMM2025)',
        'Look up the angle between true north and magnetic north for your location and date, using the WMM2025 model.'),
    'en/home/dog-chocolate-toxicity-calculator.html': (
        'Dog Ate Chocolate: How Much Is Toxic?',
        'Estimate the theobromine dose your dog took in from the chocolate type and amount and its weight. If in doubt, call a vet straight away.'),
    'en/home/engine-hours-to-miles-converter.html': (
        'Engine Hours to Miles: How Many Miles Is That?',
        'Turn an hour meter reading into equivalent mileage. Enter your engine hours and average speed to see the miles.'),
    'en/money/mega-millions-payout-calculator.html': (
        'Mega Millions Payout After Taxes: Cash or Annuity',
        'Compare the cash option with the 30 graduated annuity payments after federal and state tax. Enter the advertised jackpot and cash value.'),
    'en/health/aldrete-score-calculator.html': (
        'Aldrete Score Calculator for PACU Discharge',
        "Score a patient's recovery after anesthesia with the modified Aldrete criteria. Tick each item to see the total."),
    'en/science/piston-speed-calculator.html': (
        'Piston Speed Calculator: Mean and Peak from rpm',
        'Find mean and peak piston speed for an engine. Enter your own stroke, rpm and connecting rod length.'),
    'en/health/diabetic-ketoacidosis-calculator.html': (
        'DKA Criteria and Severity (2024 Consensus)',
        'Check diabetic ketoacidosis criteria and severity against the 2024 consensus. Enter glucose, ketones, pH and bicarbonate. Not medical advice.'),
    # 2026-12-13 batch (15)
    'us/rent/110000-a-year.html': (
        'How Much Rent Can I Afford on $110K a Year?',
        'See a monthly rent budget on a $110,000 salary by the 30% rule and by take-home pay, with rents in major cities and how to split with roommates.'),
    'pt/salario/1450-euros-brutos-liquido.html': (
        '1450 euros brutos quanto fica líquido? 2026',
        'Veja quanto recebe líquido por mês e por ano com 1450 € brutos em 2026, com Segurança Social, IRS, duodécimos, casados e dependentes.'),
    'en/math/pi-experiments-calculator.html': (
        'Estimate Pi with Random Points: Monte Carlo Simulation',
        "Throw random points or Buffon's needles and watch the estimate of π settle as the trials add up. Set the number of throws and run it."),
    'en/math/mcnemars-test-calculator.html': (
        'McNemar Test Calculator: Chi-Square and Exact p-Value',
        'Enter the paired 2×2 counts to get the chi-square statistic and an exact p-value for before-and-after or matched yes/no data.'),
    'en/sports/gacha-pity-probability-calculator.html': (
        'Gacha Pity Calculator: Chance to Get It Within N Pulls',
        "Enter your game's drop rate and pity to see your chance of landing the drop within a given number of pulls."),
    'en/convert/astronomical-distance-converter.html': (
        'AU to Light-Years, Parsecs and km Converter',
        'Type a distance in AU, light-years, parsecs or kilometres and see it in the other units at once.'),
    'it/calcolo-punteggio-tolc.html': (
        'Punteggio TOLC: calcolo per sezione (TOLC-I, TOLC-E)',
        'Inserisci risposte corrette, errate e non date per calcolare il punteggio del tuo TOLC CISIA sezione per sezione, più la prova di inglese.'),
    'en/home/iphone-installment-calculator.html': (
        'iPhone 18 Pro Monthly Payment in Korea: How Much?',
        'Pick the iPhone model and the instalment term to see how much you would pay each month in Korea.'),
    'ca/omsas-gpa-calculator.html': (
        'OMSAS GPA Calculator: Convert % to the 4.0 Scale',
        'Enter your courses to convert university grades to the OMSAS 4.0 scale and get a weighted cumulative GPA with OUAC conversions.'),
    'en/money/gdp-gap-calculator.html': (
        'Output Gap: How Far Is GDP From Potential?',
        'Enter actual and potential GDP to see how far the economy is above or below its potential output.'),
    'en/home/ielts-score-calculator.html': (
        'IELTS Overall Band Score: Average of Your 4 Skills',
        'Enter your listening, reading, writing and speaking scores to see the overall IELTS band they average out to.'),
    'en/math/hyperbolic-functions-calculator.html': (
        'sinh, cosh, tanh Calculator with Inverse Functions',
        'Enter a value to evaluate sinh, cosh, tanh and their inverse functions all at once.'),
    'en/science/mean-free-path-calculator.html': (
        'Mean Free Path Formula: λ for Gas Molecules',
        'Enter temperature, pressure and molecule diameter to find how far a gas molecule travels between collisions, using λ = kT/(√2·π·d²·p).'),
    'en/math/law-of-sines-cosines-calculator.html': (
        'Solve a Triangle from Two Sides and an Angle (SAS)',
        'Enter two sides and the angle between them to find the third side and the other two angles, with each step shown.'),
    'de/dienstwagen/vw-golf-1-prozent-regel.html': (
        'VW Golf als Dienstwagen: Was kostet er netto? 1 %-Regel',
        'Was kostet ein VW Golf 1.5 eTSI als Firmenwagen netto? Geldwerter Vorteil nach der 1 %-Regel, mit Tabelle nach Gehalt.'),
}


def esc(x):
    return html.escape(x, quote=True)


def patch(p, title, desc):
    s = p.read_text(encoding="utf-8")
    o = s
    full = title if "Hong Life" in title else title
    s = re.sub(r"<title>.*?</title>", lambda m: f"<title>{esc(full)}</title>", s, count=1, flags=re.S)
    for pat, val in ((r'(<meta name="description" content=")[^"]*', desc),
                     (r'(<meta property="og:title" content=")[^"]*', title),
                     (r'(<meta property="og:description" content=")[^"]*', desc),
                     (r'(<meta name="twitter:title" content=")[^"]*', title),
                     (r'(<meta name="twitter:description" content=")[^"]*', desc)):
        s = re.sub(pat, lambda m: m.group(1) + esc(val), s, count=1)
    if s != o:
        p.write_text(s, encoding="utf-8")
        return True
    return False


n = 0
for rel, (t, d) in T.items():
    p = SITE / rel
    if p.exists() and patch(p, t, d):
        n += 1
print("titles patched:", n, "/", len(T))
