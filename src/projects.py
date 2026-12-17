"""Fictional sample projects for the concept site."""

P = []


def proj(**k):
    P.append(k)


proj(slug='st-adrian-north-tower', name='St. Adrian Health North Patient Tower', client='St. Adrian Health', city='Franklin', st='TN', lat=35.9251, lon=-86.8689,
     market='healthcare', delivery='CM at-risk', value=286, sf='312,000 SF', year=2025, status='Completed', img='hc-exterior', region='Southeast',
     summary='A nine-story, 168-bed patient tower connected to a fully operating regional medical center, built in 22 phases without a single infection-control event.',
     challenge='The tower had to connect to the existing hospital on four floors, tie into a central plant that could not lose capacity, and rise beside an emergency department that sees 190 patients a day.',
     approach=['Pre-construction risk assessments with infection prevention for each of 22 phases', 'Full-scale mock-up of a patient room and nurse station, reviewed by 60 clinicians', 'Night utility shutdowns rehearsed with plant engineers and clinical leaders', 'Prefabricated headwalls and bathroom pods built off site to cut trade stacking'],
     results=[('41 days', 'early to substantial completion'), ('$4.1M', 'returned to the owner under the GMP'), ('0', 'infection-control events across 22 phases'), ('0.48', 'project recordable incident rate')],
     tags=['ICRA Class IV', 'LEED Silver', 'Prefabrication'])

proj(slug='lakeshore-asc', name='Lakeshore Orthopedic & Surgery Center', client='Lakeshore Orthopedic Partners', city='Naperville', st='IL', lat=41.7508, lon=-88.1535,
     market='healthcare', delivery='Design-build', value=64, sf='88,000 SF', year=2024, status='Completed', img='hc-or', region='Midwest',
     summary='A physician-owned ambulatory surgery center with ten operating rooms, two procedure rooms and 46 pre- and post-op bays, designed and built in 19 months.',
     challenge='The physician group had signed leases ending on a fixed date and needed state licensure inspections passed the first time.',
     approach=['Design-build team with a healthcare architect under one contract', 'OR layouts tested in a full-scale cardboard mock-up with surgeons', 'Medical gas certification and pressure testing tracked room by room'],
     results=[('19 months', 'from design start to first surgery'), ('3 weeks', 'ahead of the lease deadline'), ('100%', 'licensure inspections passed on first visit')],
     tags=['Design-build', 'Medical gas', 'ASC'])

proj(slug='copper-mesa-behavioral', name='Copper Mesa Behavioral Health Hospital', client='Copper Mesa Health System', city='Mesa', st='AZ', lat=33.4152, lon=-111.8315,
     market='healthcare', delivery='Progressive design-build', value=118, sf='160,000 SF', year=2026, status='Under construction', img='aerial-campus', region='Southwest',
     summary='A 144-bed inpatient behavioral health hospital with adolescent, adult and geriatric units arranged around secure courtyards.',
     challenge='Every patient-accessible surface had to be ligature-resistant, and the owner needed a fixed price before design was complete to secure financing.',
     approach=['Progressive design-build with a GMP set at 60% design and an owner off-ramp', 'Ligature-resistant hardware and fixtures tested in a two-room mock-up', 'Courtyard and unit layouts reviewed with clinical staff for sightlines'],
     results=[('60%', 'design completion when the GMP was set'), ('$2.6M', 'saved in design-phase value engineering'), ('Q3 2027', 'scheduled opening')],
     tags=['Behavioral health', 'Progressive design-build', 'Ligature-resistant'])

proj(slug='harmon-ridge-hs', name='Harmon Ridge High School', client='Harmon Ridge Community Schools', city='Fishers', st='IN', lat=39.9568, lon=-86.0134,
     market='education', delivery='CM at-risk', value=168, sf='412,000 SF', year=2025, status='Completed', img='ed-modern', region='Midwest',
     summary='A 2,400-student high school with a natatorium, 1,100-seat performing arts center and career and technical education wing, funded by a voter-approved bond.',
     challenge='The district had a referendum-fixed budget and an August opening date that could not move, on a greenfield site with poor soils.',
     approach=['Referendum estimate prepared before design and held through the GMP', 'Ground improvement and foundations released as an early package', 'Thirty-six trade packages bid publicly with 31% local participation', 'Self-performed concrete and steel erection to control the critical path'],
     results=[('21 days', 'of float remaining at turnover'), ('$1.8M', 'returned to the district for technology upgrades'), ('31%', 'of trade work awarded to local firms'), ('0', 'lost-time injuries over 1.1 million hours')],
     tags=['Bond program', 'Natatorium', 'Self-perform'])

proj(slug='brazos-engineering', name='Brazos State University Engineering Research Complex', client='Brazos State University', city='Waco', st='TX', lat=31.5493, lon=-97.1467,
     market='education', delivery='CM at-risk', value=142, sf='210,000 SF', year=2024, status='Completed', img='ed-campus', region='Texas',
     summary='Teaching and research laboratories, an ISO 7 cleanroom and a high-bay structures lab on an active campus.',
     challenge='Research labs required vibration-sensitive floors and dense lab exhaust systems, all coordinated within a fixed floor-to-floor height.',
     approach=['MEP systems coordinated to LOD 400 before fabrication', 'Vibration criteria verified with testing during construction', 'Cleanroom certified to ISO 7 before turnover'],
     results=[('11,400', 'clashes resolved in the model'), ('ISO 7', 'cleanroom certified on first test'), ('LEED Gold', 'certification')],
     tags=['Research labs', 'Cleanroom', 'LEED Gold'])

proj(slug='cedar-creek-elementary', name='Cedar Creek ISD Elementary Prototype Program', client='Cedar Creek Independent School District', city='McKinney', st='TX', lat=33.1972, lon=-96.6398,
     market='education', delivery='CM at-risk', value=112, sf='3 schools, 118,000 SF each', year=2025, status='Completed', img='aerial-bldg', region='Texas',
     summary='Three elementary schools built from one prototype design for a fast-growing district, opened over three consecutive school years.',
     challenge='Enrollment was growing by 1,500 students a year, and each school had to open in August with a 13-month build.',
     approach=['One prototype, refined after each school using lessons-learned logs', 'Trade partners retained across all three schools', 'Prevailing wage and HUB participation tracked monthly'],
     results=[('11%', 'cost reduction on schools two and three'), ('13 months', 'per school, start to opening'), ('3 of 3', 'opened on the first day of school')],
     tags=['Prototype', 'Program delivery', 'K-12'])

proj(slug='volta-cell-module', name='Volta Cell Battery Module Plant', client='Volta Cell Manufacturing', city='Cartersville', st='GA', lat=34.1651, lon=-84.8,
     market='industrial', delivery='Design-build', value=240, sf='1,050,000 SF', year=2025, status='Completed', img='ind-line', region='Southeast',
     summary='A million-square-foot battery module assembly plant with dry rooms, process utilities and a 40-foot clear production hall.',
     challenge='The owner needed production equipment installed 290 days after notice to proceed, on a site that started as farmland.',
     approach=['Design-build with mass grading and foundations released in week three', '1,184 tilt-up panels cast and erected by our own crews', 'Dry rooms and process utilities coordinated with the owner\'s equipment vendors', 'Areas turned over in sequence so equipment install could start early'],
     results=[('290 days', 'to first production-line tool-in'), ('64,000 CY', 'of concrete self-performed'), ('1,184', 'tilt-up panels'), ('0.41', 'project recordable incident rate')],
     tags=['Tilt-up', 'Dry rooms', 'Self-perform'])

proj(slug='ridgeline-foods', name='Ridgeline Foods Processing Facility', client='Ridgeline Foods', city='Greeley', st='CO', lat=40.4233, lon=-104.7091,
     market='industrial', delivery='CM at-risk', value=96, sf='240,000 SF', year=2024, status='Completed', img='ind-plant', region='Mountain',
     summary='A food processing plant with washdown production rooms, cold storage and a freezer, built to USDA and FDA sanitary design standards.',
     challenge='Sanitary design touched every trade, from slab slopes and drains to insulated metal panels and sealed penetrations.',
     approach=['Sanitary design reviews with the owner\'s food safety team at each milestone', 'Freezer underfloor heating installed and tested before slab placement', 'Room-by-room hygiene inspections before equipment set'],
     results=[('-10°F', 'freezer commissioned on schedule'), ('100%', 'USDA pre-operational inspection passed'), ('6 weeks', 'early to first production')],
     tags=['Food and beverage', 'Cold storage', 'Sanitary design'])

proj(slug='crossroads-logistics', name='Crossroads Logistics Park, Buildings 3 and 4', client='Crossroads Industrial Partners', city='Plainfield', st='IN', lat=39.7042, lon=-86.3994,
     market='industrial', delivery='Design-build', value=78, sf='1,400,000 SF', year=2023, status='Completed', img='ind-warehouse', region='Midwest',
     summary='Two speculative distribution buildings with 40-foot clear heights, ESFR sprinklers and 196 dock doors, delivered for a single tenant.',
     challenge='A national tenant signed for both buildings mid-construction and needed racking installed seven weeks sooner than planned.',
     approach=['Tilt-up panels and steel joists sequenced to enclose the tenant\'s area first', 'Slab placed in 30,000-SF pours with laser screeds', 'Racking contractor brought on site during construction under a shared logistics plan'],
     results=[('9 months', 'from notice to proceed to certificate of occupancy'), ('7 weeks', 'early turnover of the tenant area'), ('FF 60', 'average floor flatness')],
     tags=['Distribution', 'Tilt-up', 'Speculative'])

proj(slug='sterling-ridge-psh', name='Sterling Ridge Public Safety Headquarters', client='City of Sterling Ridge', city='Sterling Ridge', st='CO', lat=39.83, lon=-105.05,
     market='government', delivery='CM at-risk', value=78, sf='128,000 SF', year=2025, status='Completed', img='gov-atrium', region='Mountain',
     summary='A combined police headquarters, 911 dispatch center and emergency operations center, built as a Risk Category IV essential facility.',
     challenge='Dispatch had to move into the new building without dropping a single 911 call, and the building had to stay operational after a disaster.',
     approach=['Redundant power and cooling for dispatch, tested under full load', 'Phased cutover of radio and dispatch systems over one weekend', 'Monthly open-book reports to the city council'],
     results=[('0', 'dropped 911 calls during cutover'), ('$1.2M', 'returned to the city under the GMP'), ('LEED Silver', 'certification')],
     tags=['Essential facility', '911', 'LEED Silver'])

proj(slug='ashford-county-justice', name='Ashford County Judicial Center', client='Ashford County', city='Ashford County', st='NC', lat=35.5, lon=-80.85,
     market='government', delivery='General contracting', value=134, sf='236,000 SF', year=2024, status='Completed', img='gov-courthouse', region='Southeast',
     summary='Restoration of an 1891 courthouse and a new 14-courtroom judicial tower with secure circulation, holding and a sally port.',
     challenge='The historic courthouse stayed partly in use, and the new tower needed separate circulation for the public, judges and detainees.',
     approach=['Historic masonry and plaster restoration to Secretary of the Interior standards', 'Detention equipment and security electronics coordinated in the model', 'Courtroom mock-up reviewed by judges and the sheriff\'s office'],
     results=[('14', 'new courtrooms'), ('1891', 'courthouse restored and returned to use'), ('24%', 'MBE/WBE participation')],
     tags=['Historic restoration', 'Justice', 'Security'])

proj(slug='usace-housing', name='Unaccompanied Enlisted Housing', client='U.S. Army Corps of Engineers, Fort Worth District', city='Killeen', st='TX', lat=31.1171, lon=-97.7278,
     market='federal', delivery='Design-build', value=92, sf='300 rooms, 186,000 SF', year=2024, status='Completed', img='fed-brick', region='Texas',
     summary='Barracks for 600 soldiers, delivered through two-phase design-build with antiterrorism standoff and energy-efficient systems.',
     challenge='Strict UFC antiterrorism and energy requirements, an EM 385-1-1 safety program and RMS reporting from day one.',
     approach=['Two-phase design-build selection on best value', 'Three-phase quality control with a CQM-certified manager', 'Small-business subcontracting plan exceeded on every category'],
     results=[('600', 'soldiers housed'), ('34%', 'small-business subcontracting'), ('0', 'lost-time injuries')],
     tags=['Design-build', 'UFC antiterrorism', 'EM 385-1-1'])

proj(slug='navfac-hangar', name='Aircraft Maintenance Hangar Modernization', client='NAVFAC Mid-Atlantic', city='Virginia Beach', st='VA', lat=36.8529, lon=-75.978,
     market='federal', delivery='Design-build', value=74, sf='82,000 SF', year=2025, status='Completed', img='fed-hangar', region='Mid-Atlantic',
     summary='A two-bay maintenance hangar with high-expansion foam fire suppression, 30-ton bridge cranes and shop space, on an active air station.',
     challenge='Construction had to work around live flight operations, security escorts and a hangar door spanning 220 feet.',
     approach=['Phasing planned around the squadron\'s flight schedule', 'Fire suppression system tested with full foam discharge before acceptance', 'Escorted access and badging managed for 300 workers'],
     results=[('220 ft', 'clear hangar door span'), ('100%', 'foam discharge test passed on first attempt'), ('0', 'impacts to flight operations')],
     tags=['Hangar', 'Active installation', 'Design-build'])

proj(slug='va-clinic', name='Veterans Outpatient Clinic', client='U.S. Department of Veterans Affairs', city='Colorado Springs', st='CO', lat=38.8339, lon=-104.8214,
     market='federal', delivery='Design-build', value=58, sf='74,000 SF', year=2024, status='Completed', img='facade-concrete', region='Mountain',
     summary='A community outpatient clinic with primary care, mental health, imaging and physical therapy for 18,000 veterans.',
     challenge='VA design standards, physical security requirements and a fixed lease-expiration date at the existing clinic.',
     approach=['VA design and physical security standards confirmed at each design submission', 'Imaging equipment rooms coordinated early with vendors', 'Service-disabled veteran-owned businesses engaged through targeted outreach'],
     results=[('18,000', 'veterans served'), ('29%', 'SDVOSB subcontracting'), ('5 weeks', 'early to occupancy')],
     tags=['VA', 'Outpatient', 'SDVOSB'])

proj(slug='hyperscale-dc-b2', name='Data Center Campus, Building 2', client='Confidential hyperscale client', city='Goodyear', st='AZ', lat=33.4353, lon=-112.3577,
     market='mission-critical', delivery='CM at-risk', value=410, sf='64 MW, 480,000 SF', year=2026, status='Under construction', img='dc-hall', region='Southwest',
     summary='The second building on a hyperscale campus: two 32 MW data halls, an on-site substation interface and a liquid-cooling-ready mechanical plant.',
     challenge='The client\'s capacity was sold before design was finished. Energization had to happen 14 months after notice to proceed.',
     approach=['$180M of switchgear, generators and transformers procured before design was final', 'Electrical rooms and piping racks prefabricated off site', 'Level 1 through Level 5 commissioning planned from the first week'],
     results=[('14 months', 'target to energization'), ('31%', 'of electrical work prefabricated'), ('Level 5', 'integrated systems testing')],
     tags=['Hyperscale', 'Prefabrication', 'Commissioning'])

proj(slug='enterprise-dc', name='Enterprise Data Center Modernization', client='Fortune 100 financial services company', city='Charlotte', st='NC', lat=35.2271, lon=-80.8431,
     market='mission-critical', delivery='CM at-risk', value=86, sf='12 MW live facility', year=2024, status='Completed', img='dc-corridor', region='Southeast',
     summary='Replacement of UPS, switchgear and cooling plant inside a live enterprise data center that processes payments around the clock.',
     challenge='Every change happened inside a running facility where an outage would stop transactions across the country.',
     approach=['312 methods of procedure written, reviewed and rehearsed', 'Temporary power and cooling installed before each cutover', 'Work windows coordinated with the client\'s change-management board'],
     results=[('312', 'methods of procedure executed'), ('0', 'unplanned outages'), ('12 MW', 'of capacity modernized')],
     tags=['Live facility', 'MOP', 'Enterprise'])

MARKET_NAMES = {'education': 'Education', 'healthcare': 'Healthcare', 'industrial': 'Industrial', 'government': 'Government', 'federal': 'Federal', 'mission-critical': 'Mission Critical'}

# Other completed projects shown as dots on the national map (city, state, lat, lon, market)
DOTS = [
    ('Louisville', 'KY', 38.2527, -85.7585, 'healthcare'), ('Cincinnati', 'OH', 39.1031, -84.512, 'education'), ('Columbus', 'OH', 39.9612, -82.9988, 'industrial'),
    ('Fort Wayne', 'IN', 41.0793, -85.1394, 'healthcare'), ('Evansville', 'IN', 37.9716, -87.5711, 'industrial'), ('Lafayette', 'IN', 40.4167, -86.8753, 'education'),
    ('Bloomington', 'IN', 39.1653, -86.5264, 'education'), ('South Bend', 'IN', 41.6764, -86.252, 'government'), ('Detroit', 'MI', 42.3314, -83.0458, 'industrial'),
    ('Grand Rapids', 'MI', 42.9634, -85.6681, 'healthcare'), ('Milwaukee', 'WI', 43.0389, -87.9065, 'healthcare'), ('Madison', 'WI', 43.0731, -89.4012, 'education'),
    ('Minneapolis', 'MN', 44.9778, -93.265, 'mission-critical'), ('Des Moines', 'IA', 41.5868, -93.625, 'industrial'), ('Peoria', 'IL', 40.6936, -89.589, 'healthcare'),
    ('Springfield', 'IL', 39.7817, -89.6501, 'government'), ('St. Louis', 'MO', 38.627, -90.1994, 'healthcare'), ('Kansas City', 'MO', 39.0997, -94.5786, 'mission-critical'),
    ('Omaha', 'NE', 41.2565, -95.9345, 'mission-critical'), ('Memphis', 'TN', 35.1495, -90.049, 'industrial'), ('Knoxville', 'TN', 35.9606, -83.9207, 'education'),
    ('Chattanooga', 'TN', 35.0456, -85.3097, 'industrial'), ('Birmingham', 'AL', 33.5186, -86.8104, 'healthcare'), ('Huntsville', 'AL', 34.7304, -86.5861, 'federal'),
    ('Savannah', 'GA', 32.0809, -81.0912, 'industrial'), ('Augusta', 'GA', 33.4735, -82.0105, 'federal'), ('Greenville', 'SC', 34.8526, -82.394, 'industrial'),
    ('Columbia', 'SC', 34.0007, -81.0348, 'government'), ('Raleigh', 'NC', 35.7796, -78.6382, 'education'), ('Durham', 'NC', 35.994, -78.8986, 'healthcare'),
    ('Richmond', 'VA', 37.5407, -77.436, 'government'), ('Norfolk', 'VA', 36.8508, -76.2859, 'federal'), ('Baltimore', 'MD', 39.2904, -76.6122, 'healthcare'),
    ('Pittsburgh', 'PA', 40.4406, -79.9959, 'education'), ('Philadelphia', 'PA', 39.9526, -75.1652, 'healthcare'), ('Fort Bragg area', 'NC', 35.139, -79.006, 'federal'),
    ('Jacksonville', 'FL', 30.3322, -81.6557, 'federal'), ('Orlando', 'FL', 28.5383, -81.3792, 'healthcare'), ('Tampa', 'FL', 27.9506, -82.4572, 'education'),
    ('Houston', 'TX', 29.7604, -95.3698, 'healthcare'), ('San Antonio', 'TX', 29.4241, -98.4936, 'federal'), ('Austin', 'TX', 30.2672, -97.7431, 'mission-critical'),
    ('Fort Worth', 'TX', 32.7555, -97.3308, 'education'), ('Oklahoma City', 'OK', 35.4676, -97.5164, 'federal'), ('Tulsa', 'OK', 36.154, -95.9928, 'industrial'),
    ('Little Rock', 'AR', 34.7465, -92.2896, 'healthcare'), ('Albuquerque', 'NM', 35.0844, -106.6504, 'federal'), ('Tucson', 'AZ', 32.2226, -110.9747, 'education'),
    ('Chandler', 'AZ', 33.3062, -111.8413, 'mission-critical'), ('Las Vegas', 'NV', 36.1699, -115.1398, 'government'), ('Salt Lake City', 'UT', 40.7608, -111.891, 'mission-critical'),
    ('Boise', 'ID', 43.615, -116.2023, 'industrial'), ('Colorado Springs', 'CO', 38.8339, -104.8214, 'federal'), ('Fort Collins', 'CO', 40.5853, -105.0844, 'education'),
    ('Cheyenne', 'WY', 41.14, -104.8202, 'mission-critical'), ('Sacramento', 'CA', 38.5816, -121.4944, 'healthcare'), ('San Diego', 'CA', 32.7157, -117.1611, 'federal'),
    ('Portland', 'OR', 45.5152, -122.6784, 'industrial'), ('Seattle', 'WA', 47.6062, -122.3321, 'healthcare'), ('Hartford', 'CT', 41.7658, -72.6734, 'healthcare'),
    ('Boston', 'MA', 42.3601, -71.0589, 'education'), ('Albany', 'NY', 42.6526, -73.7562, 'government'), ('Newark', 'NJ', 40.7357, -74.1724, 'mission-critical'),
    ('Charleston', 'WV', 38.3498, -81.6326, 'government'), ('Jackson', 'MS', 32.2988, -90.1848, 'healthcare'), ('New Orleans', 'LA', 29.9511, -90.0715, 'federal'),
    ('Fargo', 'ND', 46.8772, -96.7898, 'industrial'), ('Sioux Falls', 'SD', 43.5446, -96.7311, 'healthcare'), ('Wichita', 'KS', 37.6872, -97.3301, 'industrial'),
]
