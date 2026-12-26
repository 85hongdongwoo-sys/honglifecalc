/* 공휴일 자료 — 공식 발표로 확인한 날짜만 넣어요.
   한국: 우주항공청 「2027년 월력요항」(2026-06-29 발표), 한국천문연구원 천문우주지식정보 2027년 공휴일 표
   미국: U.S. Office of Personnel Management(OPM) Federal Holidays 2026·2027 (토요일 공휴일은 금요일, 일요일 공휴일은 월요일에 쉼)
   s: 1이면 대체공휴일·대신 쉬는 날 */
window.HL_HOLIDAYS = {
  KR: {
    '2026-12-25': ['기독탄신일', 'Christmas Day'],
    '2027-01-01': ['신정', "New Year's Day"],
    '2027-02-06': ['설날 연휴', 'Seollal holiday'],
    '2027-02-07': ['설날', 'Seollal (Lunar New Year)'],
    '2027-02-08': ['설날 연휴', 'Seollal holiday'],
    '2027-02-09': ['대체공휴일(설날)', 'Substitute holiday (Seollal)', 1],
    '2027-03-01': ['3·1절', 'Independence Movement Day'],
    '2027-05-01': ['노동절', 'Labor Day'],
    '2027-05-03': ['대체공휴일(노동절)', 'Substitute holiday (Labor Day)', 1],
    '2027-05-05': ['어린이날', "Children's Day"],
    '2027-05-13': ['부처님오신날', "Buddha's Birthday"],
    '2027-06-06': ['현충일', 'Memorial Day'],
    '2027-07-17': ['제헌절', 'Constitution Day'],
    '2027-07-19': ['대체공휴일(제헌절)', 'Substitute holiday (Constitution Day)', 1],
    '2027-08-15': ['광복절', 'Liberation Day'],
    '2027-08-16': ['대체공휴일(광복절)', 'Substitute holiday (Liberation Day)', 1],
    '2027-09-14': ['추석 연휴', 'Chuseok holiday'],
    '2027-09-15': ['추석', 'Chuseok'],
    '2027-09-16': ['추석 연휴', 'Chuseok holiday'],
    '2027-10-03': ['개천절', 'National Foundation Day'],
    '2027-10-04': ['대체공휴일(개천절)', 'Substitute holiday (Foundation Day)', 1],
    '2027-10-09': ['한글날', 'Hangul Day'],
    '2027-10-11': ['대체공휴일(한글날)', 'Substitute holiday (Hangul Day)', 1],
    '2027-12-25': ['기독탄신일', 'Christmas Day'],
    '2027-12-27': ['대체공휴일(기독탄신일)', 'Substitute holiday (Christmas)', 1]
  },
  US: {
    '2026-01-01': ['신정', "New Year's Day"],
    '2026-01-19': ['마틴 루서 킹 기념일', 'Martin Luther King Jr. Day'],
    '2026-02-16': ['대통령의 날', "Washington's Birthday"],
    '2026-05-25': ['메모리얼 데이', 'Memorial Day'],
    '2026-06-19': ['준틴스', 'Juneteenth'],
    '2026-07-03': ['독립기념일(대신 쉬는 날)', 'Independence Day (observed)', 1],
    '2026-09-07': ['노동절', 'Labor Day'],
    '2026-10-12': ['콜럼버스 데이', 'Columbus Day'],
    '2026-11-11': ['재향군인의 날', 'Veterans Day'],
    '2026-11-26': ['추수감사절', 'Thanksgiving Day'],
    '2026-12-25': ['크리스마스', 'Christmas Day'],
    '2027-01-01': ['신정', "New Year's Day"],
    '2027-01-18': ['마틴 루서 킹 기념일', 'Martin Luther King Jr. Day'],
    '2027-02-15': ['대통령의 날', "Washington's Birthday"],
    '2027-05-31': ['메모리얼 데이', 'Memorial Day'],
    '2027-06-18': ['준틴스(대신 쉬는 날)', 'Juneteenth (observed)', 1],
    '2027-07-05': ['독립기념일(대신 쉬는 날)', 'Independence Day (observed)', 1],
    '2027-09-06': ['노동절', 'Labor Day'],
    '2027-10-11': ['콜럼버스 데이', 'Columbus Day'],
    '2027-11-11': ['재향군인의 날', 'Veterans Day'],
    '2027-11-25': ['추수감사절', 'Thanksgiving Day'],
    '2027-12-24': ['크리스마스(대신 쉬는 날)', 'Christmas Day (observed)', 1]
  }
};
window.HL_HOLIDAY_RANGE = { KR: ['2026-12', '2027-12'], US: ['2026-01', '2027-12'] };
