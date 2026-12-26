"""High-intent landing pages (service + borough, and specialty services).
Imported by build.py. Every fact here must already be true on the site:
licensed NY plumbers and electricians, NYC HIC License #621290, one contract,
one project lead, permits filed by the licensed trades. No prices, no invented
projects, no reviews."""

LANDINGS = [
 dict(
  path="/services/brownstone-renovation/", svc="gut-renovations",
  title="Brownstone & Townhouse Renovation in NYC",
  seo_title="Brownstone & Townhouse Renovation NYC | One Build",
  desc="Brownstone and townhouse renovations in Brooklyn and Manhattan: structure, plumbing, electrical and finishes from one licensed crew. Call (888) 781-7547.",
  kicker="Brownstones & Townhouses", hero="brownstone-gut-spray-foam-bay-window",
  lead="Parlor floors, garden levels and full-house gut renovations, built by one licensed crew from the studs out.",
  area=["Brooklyn", "Manhattan"],
  sections=[
   ("A house with a hundred years behind the walls.", [
    "A brownstone or townhouse renovation is several projects stacked on top of each other: a kitchen on the parlor or garden floor, two or three bathrooms, a new electrical service, plumbing that has to run up through every level, and often a stair, a rear extension or a roof deck. Each floor depends on the one below it, which is why the order of work matters more here than almost anywhere else in the city.",
    "Open the walls in an older row house and you usually find some mix of galvanized or cast-iron pipe, wiring that was extended rather than replaced, joists that were notched by earlier trades, and floors that are no longer level. None of that is a reason to panic. It is a reason to have the plumber, the electrician and the carpenter looking at the same opened wall on the same day, which is exactly how One Build runs.",
   ]),
   ("How we sequence a whole-house job.", [
    "Demolition is followed by a full look at the structure with you, so framing repairs, new beams or sistered joists are settled before anything else goes in. Then the risers: new supply and drain lines, gas where you need it, and the electrical service and panel sized for the house you are building, not the one you bought. Low-voltage, network, speaker and shade wiring are pulled at the same time, floor by floor.",
    "Inspections happen with everything visible. Only then do insulation, drywall or plaster, tile, millwork and paint go in, working from the top floor down so finished rooms are not used as a hallway for the rest of the job. One project lead runs that schedule for every trade and is the person you call.",
   ]),
   ("Original details are part of the scope.", [
    "Plaster moldings, ceiling medallions, pocket doors, mantels and stair balusters are protected during demolition and worked around wherever we can. When a wall or ceiling has to open for a new pipe or circuit, we plan the route to limit the damage and patch or match the plaster and trim so the repair does not show. Exposed brick stays exposed where it works, and gets cleaned and repointed where it does not.",
   ]),
   ("Floor by floor.", [
    "Garden level: often a rental or a family room, and the place where moisture, low ceilings and the main electrical and water service all meet. Parlor floor: the tall rooms, usually where the kitchen moves and where original trim matters most. Upper floors: bedrooms and the added bathrooms, which decide where the new plumbing risers go. We plan all of them on one drawing, even if you're only building one or two floors now, so later phases don't mean opening finished walls.",
   ]),
   ("What a brownstone renovation costs.", [
    "Brick Underground's published NYC example puts a 3,200 square foot brownstone at about $800,000 to $960,000 for mechanicals, kitchens, baths, flooring, roof, windows and facade, and well above that with major structural changes or top finishes. Those are published market figures, not our quote. A partial renovation of one or two floors costs far less. Your number comes from a walkthrough and a written scope, broken out by trade.",
   ]),
   ("Landmarks, permits and the paperwork.", [
    "Many Brooklyn and Manhattan brownstones sit inside historic districts, where the Landmarks Preservation Commission generally has to approve work that touches the building, and sometimes interior work that needs a Department of Buildings permit. We check your address early, because that approval adds time before work can start. Plumbing and electrical permits are filed by our licensed New York plumbers and electricians under their own licenses, and the construction work is covered under our NYC Home Improvement Contractor license, #621290. Structural changes are filed with stamped drawings from a licensed engineer or architect.",
   ]),
  ],
  includes=["Structural repairs, new beams and joist work", "New plumbing risers, supply and drains", "Electrical service, panel and new circuits", "Kitchens on the parlor or garden floor", "Bathrooms on every level", "Insulation, drywall and plaster repair", "Millwork, stairs and original detail restoration", "Lighting, shades, audio and network pre-wire"],
  faq=[
   ("How long does a brownstone or townhouse renovation take?", "Longer than an apartment of the same size, because there are more floors, more mechanical systems and often structural or facade work. Landmarks approval in a historic district adds time before work starts. You get a written schedule with the proposal after the walkthrough."),
   ("Can we live in the house during the renovation?", "For a single floor, sometimes. For a full gut renovation, most clients stay elsewhere, because water, power and heat are off in stages and the stair becomes the main route for materials. We talk through what staying would look like at the walkthrough."),
   ("Do I need Landmarks approval?", "If the house is an individual landmark or in a historic district, the Landmarks Preservation Commission generally requires a permit for work on the building, and sometimes for interior work that needs a Department of Buildings permit. Check your address on the LPC map early."),
   ("Can you keep the original moldings and mantels?", "Yes. Original details are protected during demolition and worked around wherever possible, and plaster and trim are patched or matched when a wall has to be opened."),
   ("Who files the permits?", "Our licensed plumbers and electricians file their own permits, the construction work is covered under our NYC HIC license #621290, and structural work is filed with a licensed engineer or architect."),
  ],
  gallery=["brownstone-gut-spray-foam-bay-window", "brownstone-hallway-rough-in", "brownstone-rough-in", "fireplace-tv-before", "fireplace-tv-after", "brick-loft-kitchen", "greek-key-shower", "oak-stair-runner-iron-railing"],
  related=["gut-renovations", "kitchens", "bathrooms"],
  reads=[("Historic home renovation in NYC", "/blog/historic-home-renovation-nyc/"), ("Skim coating and plaster repair", "/blog/skim-coat-plaster-repair-prewar/"), ("Cost of a gut renovation", "/blog/cost-of-gut-renovation-nyc/")],
  areas=[("Park Slope", "/areas/brooklyn/park-slope/"), ("Brooklyn Heights", "/areas/brooklyn/brooklyn-heights/"), ("Upper West Side", "/areas/manhattan/upper-west-side/"), ("Greenwich Village", "/areas/manhattan/greenwich-village/")],
 ),
 dict(
  path="/services/general-contractor/", svc="renovations",
  title="General Contractor in NYC",
  seo_title="General Contractor NYC | Licensed Design-Build | One Build",
  desc="General contractor in NYC for homes and apartments: construction, licensed plumbing and electrical under one contract. HIC #621290. (888) 781-7547.",
  kicker="General Contracting", hero="vaulted-framing",
  lead="Construction, licensed plumbing, licensed electrical and low-voltage work under one contract, one schedule and one project lead.",
  area=["Manhattan", "Brooklyn", "Queens", "Staten Island", "Long Island", "Westchester"],
  sections=[
   ("What a general contractor is supposed to do.", [
    "On a renovation, the general contractor is the company responsible for the whole job: the schedule, the trades, the permits, the building paperwork and the result. In practice, many general contractors in New York run a small carpentry crew and subcontract everything else, so your plumber, electrician and low-voltage installer each answer to a different company. When something goes wrong between them, you are the one making phone calls.",
    "One Build NYC is set up the other way around. We are a design-build company, which means one firm plans the work with you and builds it under one contract. The licensed plumbers, licensed electricians and automation specialists are part of the same team and work from the same scope and schedule as the construction crew.",
   ]),
   ("Why one contract changes the job.", [
    "Most renovation delays happen between trades, not inside them. The wall gets closed before the speaker wire is in. The tile setter arrives before the plumbing inspection. The electrician waits on the carpenter who waits on the plumber. With one contract, rough-in for plumbing, electrical and low voltage happens together, gets inspected together, and is documented before anything is closed up.",
    "It also simplifies the paperwork. A co-op or condo board gets one insurance package and one set of license documents. You get one written proposal with the scope broken out by trade, so you can see where the money goes, and one project lead who is your point of contact from the walkthrough to the final handoff.",
   ]),
   ("Licensed where the city requires it.", [
    "In New York City, home improvement work needs a Home Improvement Contractor license from the Department of Consumer and Worker Protection; ours is #621290, and One Build NYC is a trade name of ISL Progress Inc. Plumbing and electrical work has to be done by city-licensed plumbers and electricians, who file their own permits with the Department of Buildings. We are fully insured and provide certificates of insurance to building management on request.",
   ]),
   ("How to choose a general contractor in NYC.", [
    "Ask for the Home Improvement Contractor license number and look it up on the city's website. Ask who does the plumbing and electrical, and under whose license the permits get filed. Ask for a certificate of insurance made out to your building, not a photocopy. Then compare proposals line by line: the cheapest one is often missing something you'll pay for later.",
    "Get the payment schedule in writing, tied to finished stages of work, and ask who runs the job day to day and how you reach that person. A contractor who answers those questions easily is usually easier to work with once the walls are open.",
   ]),
   ("General contractor in Brooklyn, Manhattan and beyond.", [
    "In Brooklyn we work in brownstones, rowhouses, lofts and condos, where the job is usually old structure and old pipe behind good bones. In Manhattan it's mostly co-ops and condos, so the board package, the freight elevator and the work hours shape the schedule. In Queens and Staten Island it's more houses, with basements, additions and decks. We also work on Long Island and in Westchester.",
   ]),
   ("What we take on.", [
    "Single rooms and whole homes: kitchens, bathrooms, full gut renovations, basements, additions, decks and patios, plus commercial interiors and build-outs. Because our sister company handles the low-voltage side on the same schedule, lighting control, motorized shades, audio, network and home theater wiring are planned with the construction instead of added after. We work alongside your architect or interior designer when you have one, and tell you upfront when a project needs stamped drawings.",
   ]),
  ],
  includes=["One walkthrough with every trade", "One written proposal, broken out by trade", "Permits and DOB filings by licensed pros", "Co-op and condo board packages and COIs", "Demolition, framing, drywall and finishes", "Licensed plumbing and electrical", "Low-voltage, network and AV pre-wire", "One project lead from start to handoff"],
  faq=[
   ("What's the difference between a general contractor and design-build?", "A general contractor builds from someone else's plans and usually subcontracts the trades. Design-build means one company plans and builds the whole project under one contract. At One Build, the licensed plumbers, electricians and automation specialists work from the same scope and schedule as the construction crew."),
   ("Are you licensed and insured?", "Yes. We hold NYC Home Improvement Contractor License #621290, plumbing and electrical work is done by licensed New York professionals, and we are fully insured. We provide certificates of insurance to building management on request."),
   ("Do you work with my architect or designer?", "Yes. We build to your architect's or designer's drawings and coordinate with them during the job. If you don't have one, we plan layouts, finishes, lighting and technology with you."),
   ("How do you price a project?", "Every project is priced after a walkthrough, because layouts, building rules and finishes change the number. You get one written proposal with the scope broken out by trade, and any change is priced in writing before it is done."),
   ("What areas do you cover?", "Manhattan, Brooklyn, Queens, Staten Island, Long Island and Westchester, for homes and commercial spaces."),
  ],
  gallery=["vaulted-framing", "vaulted-scaffolding", "vaulted-finishes", "vaulted-feature-wall", "panel-rough-in-steel-studs", "kitchen-rough-in-blocking", "protected-job-site", "glass-house-kitchen"],
  related=["renovations", "gut-renovations", "commercial"],
  reads=[("How to hire a licensed renovation contractor", "/blog/licensed-renovation-contractor-nyc/"), ("Contractor payment schedules in NYC", "/blog/contractor-payment-schedule-nyc/"), ("Bathroom renovation: the order of trades", "/blog/bathroom-renovation-order-of-trades/")],
  areas=[("Manhattan", "/areas/manhattan/"), ("Brooklyn", "/areas/brooklyn/"), ("Queens", "/areas/queens/"), ("Staten Island", "/areas/staten-island/")],
 ),
 dict(
  path="/services/gut-renovations/manhattan/", svc="gut-renovations",
  title="Gut Renovation in Manhattan",
  seo_title="Gut Renovation in Manhattan | One Build NYC",
  desc="Manhattan gut renovations in co-ops, condos, lofts and townhouses: board packages, DOB filings and licensed plumbing and electrical under one contract.",
  kicker="Gut Renovations · Manhattan", hero="high-rise-prewire-protected",
  lead="Co-op, condo, loft and townhouse gut renovations, run inside your building's rules by one licensed crew.",
  area=["Manhattan"],
  sections=[
   ("In Manhattan, the building is part of the job.", [
    "Most Manhattan gut renovations happen in co-ops and condos, and that changes the project before a single wall comes down. The board and managing agent review the plans, the building's architect may comment on them, the alteration agreement sets the work hours and the deposit, and the freight elevator has to be booked for every delivery and every load of debris. A gut renovation that ignores those rules does not get faster. It gets stopped.",
    "We plan for the building from the first walkthrough. Every trade looks at the space, the risers and the alteration agreement with you, and the layout is checked against the building's rules, such as restrictions on putting a kitchen or bathroom over a neighbor's living space, before the proposal is written.",
   ]),
   ("Board package, asbestos and DOB filings.", [
    "Once the design is settled, we assemble the board package: plans, scope, schedule, licenses and certificates of insurance for the managing agent and the reviewing architect. After the board signs off, the asbestos assessment and Department of Buildings filings follow. Plumbing and electrical permits are filed by our licensed New York plumbers and electricians, and layout or structural changes are filed with drawings from a licensed architect or engineer.",
    "Because construction, plumbing, electrical and low-voltage work are under one contract, the building deals with one company, one insurance package and one contact. That matters to a board deciding whether to let a crew open up a unit above someone else's ceiling.",
   ]),
   ("Built in the right order, inside the building's hours.", [
    "Demolition is followed by rough-in for every trade at once: new supply and drain lines tied into the risers, a new panel and circuits, and the network, speaker, lighting control and shade wiring that should never be surface-mounted in a finished Manhattan apartment. Inspections happen with everything visible. Only then do insulation, drywall, tile, millwork and finishes go in.",
    "Hallways and elevators are protected, debris leaves on the building's schedule, and noisy work stays inside permitted hours. At the end, final inspections, the building walk-through and the close-out documents the board needs to return your deposit are part of the job, not an afterthought.",
   ]),
   ("Lofts and townhouses too.", [
    "Not every Manhattan gut renovation is in a co-op. Tribeca and Chelsea lofts bring big open plans, exposed structure and long runs for lighting and shades. Townhouses on the Upper East Side, Upper West Side and in the Village add multiple floors, older mechanicals and, in historic districts, Landmarks approval. The sequence is the same: plan with every trade, rough in together, inspect, then close up once.",
   ]),
  ],
  includes=["Alteration agreement review and board package", "Certificates of insurance for the building", "Asbestos assessment and DOB filings", "Demolition with hallway and elevator protection", "Plumbing tied into building risers", "New panel, circuits and lighting rough-in", "Low-voltage, network, shade and speaker pre-wire", "Close-out documents for the deposit"],
  faq=[
   ("How long does a Manhattan gut renovation take?", "A whole-apartment gut renovation usually runs several months of work, depending on size, permits and finishes, and board review adds time before work starts. You get a written schedule with the proposal."),
   ("Can I move my kitchen or bathroom in a co-op?", "Sometimes. Many buildings restrict putting a wet room over a neighbor's living space, and the location of the risers decides where drains can go. We check the alteration agreement and the risers before design."),
   ("Who deals with the managing agent?", "We do. We prepare the board package and certificates of insurance, schedule the freight elevator and work hours with the building, and handle the close-out paperwork."),
   ("Do I need an architect?", "Often, especially when the layout changes or the building requires stamped drawings. We work alongside your architect or tell you upfront when one is required."),
   ("Is a gut renovation the right time to add smart home wiring?", "Yes. With the walls open, network, speaker, lighting control and shade wiring go in during rough-in, so nothing is surface-mounted later."),
  ],
  gallery=["high-rise-prewire-protected", "panel-rough-in-steel-studs", "steel-stud-rough-in", "ceiling-rough-in", "beamed-kitchen", "double-vanity-marble-shower", "terrace-solar-shades-manhattan", "loft-shades-built-ins-wide"],
  related=["gut-renovations", "kitchens", "bathrooms"],
  reads=[("The NYC co-op and condo alteration process", "/blog/nyc-co-op-condo-renovation-alteration-process/"), ("Condo gut renovation in NYC", "/blog/condo-gut-renovation-nyc/"), ("Co-op board approval delays", "/blog/coop-board-approval-delays-nyc/")],
  areas=[("Upper East Side", "/areas/manhattan/upper-east-side/"), ("Upper West Side", "/areas/manhattan/upper-west-side/"), ("Tribeca", "/areas/manhattan/tribeca/"), ("Chelsea", "/areas/manhattan/chelsea/"), ("Greenwich Village", "/areas/manhattan/greenwich-village/")],
 ),
 dict(
  path="/services/kitchens/manhattan/", svc="kitchens",
  title="Kitchen Remodeling in Manhattan",
  seo_title="Kitchen Remodeling in Manhattan | One Build NYC",
  desc="Manhattan kitchen remodels in co-ops, condos and lofts: layout, cabinets, plumbing, gas, circuits and lighting by one licensed crew. Call (888) 781-7547.",
  kicker="Kitchens · Manhattan", hero="beamed-kitchen",
  lead="Co-op, condo and loft kitchens, planned around your building's rules and built by one licensed crew.",
  area=["Manhattan"],
  sections=[
   ("Small footprints, big expectations.", [
    "A Manhattan kitchen usually has to do more in less space than anywhere else in the city. Opening it to the living room, fitting a full-size range and a dishwasher into a galley, adding an island or a peninsula where a wall used to be, finding room for a washer and dryer: these are common requests, and almost every one of them touches plumbing, gas and electrical at the same time.",
    "That is why we plan the whole kitchen at the first walkthrough with every trade in the room. Cabinet layout, the sink and range locations, the appliance circuits, the venting and the lighting are decided together, so the walls only get closed once.",
   ]),
   ("The building decides what can move.", [
    "Most Manhattan kitchen remodels happen in co-ops and condos, where moving a sink or range usually needs the building's approval and a plumbing or gas permit. Some buildings restrict where wet rooms can go, venting options depend on the building, and in-unit laundry may or may not be allowed. We review the alteration agreement before design, prepare the board paperwork and certificates of insurance, and our licensed plumbers and electricians file their own permits.",
    "Work runs inside the building's hours, and the freight elevator is booked for cabinets, countertop slabs and debris. Cabinets and stone are measured, templated and delivered on the same schedule as the rest of the job, so nothing sits in the hallway waiting.",
   ]),
   ("Power, gas and light, done right.", [
    "A new kitchen needs dedicated circuits for the range, dishwasher, refrigerator, microwave and any built-in appliances, GFCI protection near water, and new lighting circuits. Older apartments often need a panel upgrade to carry the load, especially when a gas range is being replaced with induction. We lay out recessed, under-cabinet, pendant and toe-kick lighting with dimming, and can add scene keypads and ceiling speakers while the ceiling is open.",
   ]),
   ("Finishes and selections.", [
    "We can source and install cabinets, countertops, backsplash and fixtures, or install what you and your designer select. Either way, measurements, templates and lead times are coordinated with the rest of the schedule, and finishes are chosen early so costs and dates are known before demolition starts.",
   ]),
  ],
  includes=["Layout and cabinetry installation", "Countertops, backsplash and tile", "Sink, dishwasher, gas and water lines", "Dedicated appliance circuits and panel work", "Recessed, under-cabinet and pendant lighting", "Board paperwork, COIs and permits", "Freight elevator and work-hour scheduling", "Laundry hookups where the building allows"],
  faq=[
   ("Can I move the sink or range in my co-op kitchen?", "Usually, with the building's approval. Moving plumbing or gas typically needs a permit filed by a licensed plumber, and the board may need to approve the new layout. We check the alteration agreement first."),
   ("How long does a Manhattan kitchen remodel take?", "Once cabinets and materials are in hand, a typical kitchen takes several weeks of on-site work. Cabinet lead times and board approvals often add time before work starts. You get a written schedule with the proposal."),
   ("Can I switch from gas to induction?", "Often, yes. Induction usually needs a dedicated circuit and sometimes a panel upgrade. Our licensed electricians check the capacity and file the permit, and the gas line is capped by a licensed plumber."),
   ("Can I add a washer and dryer in my kitchen?", "It depends on the building. Many co-ops and condos restrict in-unit laundry. Where it's allowed, it needs water, a drain, a dedicated circuit and a vent or a ventless dryer, and the board will want to see the plan."),
   ("Do you supply cabinets and countertops?", "We can source and install them, or install what you or your designer choose, with measurements and deliveries coordinated with the rest of the job."),
  ],
  gallery=["beamed-kitchen", "condo-kitchen-peninsula-stools", "condo-kitchen-open-living", "white-oak-kitchen-quartzite-island", "white-oak-kitchen-island-pendants", "blue-kitchen-galley-window-shade", "white-slab-kitchen-peninsula", "kitchen-rough-in-blocking"],
  related=["kitchens", "electrical", "plumbing"],
  reads=[("NYC kitchen renovation cost", "/blog/nyc-kitchen-renovation-cost/"), ("Gas to induction in an NYC apartment", "/blog/gas-to-induction-nyc-apartment/"), ("Washer and dryer in an NYC apartment", "/blog/washer-dryer-nyc-apartment/")],
  areas=[("Upper East Side", "/areas/manhattan/upper-east-side/"), ("Upper West Side", "/areas/manhattan/upper-west-side/"), ("Tribeca", "/areas/manhattan/tribeca/"), ("Chelsea", "/areas/manhattan/chelsea/")],
 ),
 dict(
  path="/services/kitchens/brooklyn/", svc="kitchens",
  title="Kitchen Remodeling in Brooklyn",
  seo_title="Kitchen Remodeling in Brooklyn | One Build NYC",
  desc="Brooklyn kitchen remodels in brownstones, rowhouses, lofts and condos: layout, plumbing, gas, circuits and lighting by one licensed crew. (888) 781-7547.",
  kicker="Kitchens · Brooklyn", hero="brick-loft-kitchen",
  lead="Brownstone, rowhouse, loft and condo kitchens, opened up and rebuilt by one licensed crew.",
  area=["Brooklyn"],
  sections=[
   ("Opening up the kitchen.", [
    "In Brooklyn, the most common kitchen request is to open it up: join the kitchen to the dining room or the parlor, take down a wall that cuts the floor in two, or move the kitchen from a cramped rear room to the middle of the house. In brownstones and rowhouses that often means a beam, because the wall in the way is frequently carrying the floor above. In converted lofts it usually means long runs for power and plumbing across an open floor.",
    "Whether a wall is load-bearing can't be judged by looking. Removing one requires a Department of Buildings alteration permit filed by a licensed engineer or architect, who designs the new beam and supports. We bring in the engineer, coordinate the filing and build to the stamped drawings as part of the same job.",
   ]),
   ("What old walls hide.", [
    "Brooklyn kitchens are often in buildings that have been renovated several times, and the walls show it. Galvanized supply lines, old cast-iron drains, ungrounded or overloaded circuits and gas piping that was extended rather than replaced are all common. We plan new appliance circuits, gas and water lines with the layout instead of reusing whatever is there, and our licensed plumbers and electricians file the permits for that work.",
    "Exposed brick, arched openings, original floors and mantels are kept where they work. The new kitchen is designed around them, not the other way around.",
   ]),
   ("Built on one schedule.", [
    "Demolition, framing, plumbing and electrical rough-in, inspections, then cabinets, countertops, backsplash and lighting: every step runs on one schedule managed by one project lead. Cabinets and stone are measured and templated in time to arrive when the room is ready for them, so the kitchen is out of commission for as short a stretch as possible.",
    "Lighting is designed with the kitchen, not added at the end: recessed, under-cabinet and pendant lighting on dimmers, with scene keypads and ceiling speakers if you want them, all wired while the walls and ceiling are open.",
   ]),
   ("Condos and co-ops in Brooklyn.", [
    "Newer condos in Williamsburg, Downtown Brooklyn and elsewhere bring their own rules, much like Manhattan buildings: alteration agreements, certificates of insurance, work hours and elevator bookings. We prepare the building paperwork and schedule the work inside the building's hours.",
   ]),
  ],
  includes=["Wall removal with engineered beams", "Layout, cabinetry and islands", "Countertops, backsplash and tile", "New gas, water and drain lines", "Dedicated appliance circuits and panel work", "Recessed, under-cabinet and pendant lighting", "Exposed brick and original details kept", "Building paperwork for condos and co-ops"],
  faq=[
   ("Can you remove the wall between my kitchen and dining room?", "Often, yes. If the wall is load-bearing, a licensed engineer or architect designs the new beam and files the Department of Buildings permit, and we build to the stamped drawings."),
   ("How long does a Brooklyn kitchen remodel take?", "Once cabinets and materials are in hand, a typical kitchen takes several weeks of on-site work. Structural work, Landmarks approval or cabinet lead times can add time. You get a written schedule with the proposal."),
   ("Will you keep my exposed brick?", "Yes, where it works. Brick is protected during demolition and cleaned or repointed as needed, and the new kitchen is designed around it."),
   ("Do I need a permit to remodel my kitchen?", "Usually, if plumbing, gas or electrical circuits are moved or added, or walls change. Our licensed plumbers and electricians file their own permits, and structural work is filed with a licensed engineer or architect."),
   ("Can you add a laundry hookup at the same time?", "Yes, where the building allows it. Water, drain, a dedicated circuit and venting are planned with the kitchen."),
  ],
  gallery=["brick-loft-kitchen", "brick-loft-before", "blue-kitchen-wall-opening-peninsula", "blue-kitchen-range-wall-pendants", "blue-kitchen-peninsula-stools", "blue-shaker-kitchen-waterfall-peninsula", "oak-kitchen-waterfall-island", "kitchen-rough-in-blocking"],
  related=["kitchens", "gut-renovations", "electrical"],
  reads=[("Open-concept kitchen remodels", "/blog/open-concept-kitchen-remodel-nyc/"), ("Removing a wall in an NYC apartment", "/blog/removing-wall-nyc-apartment/"), ("Kitchen island renovation", "/blog/kitchen-island-renovation-nyc/")],
  areas=[("Park Slope", "/areas/brooklyn/park-slope/"), ("Brooklyn Heights", "/areas/brooklyn/brooklyn-heights/"), ("Williamsburg", "/areas/brooklyn/williamsburg/")],
 ),
 dict(
  path="/services/bathrooms/queens/", svc="bathrooms",
  title="Bathroom Renovation in Queens",
  seo_title="Bathroom Renovation in Queens | One Build NYC",
  desc="Queens bathroom renovations in houses, co-ops and condos: walk-in showers, tile, fixtures and licensed plumbing, permitted and inspected. (888) 781-7547.",
  kicker="Bathrooms · Queens", hero="blue-subway-bath",
  lead="Full bathroom renovations for Queens houses, co-ops and condos, with licensed plumbing and proper waterproofing.",
  area=["Queens"],
  sections=[
   ("Every kind of Queens bathroom.", [
    "Queens has every kind of bathroom: compact baths in prewar co-ops in Jackson Heights and Forest Hills, full baths in attached and detached houses in Astoria and Bayside, and newer condo baths in Long Island City. Typical projects include tub-to-shower conversions, full gut renovations with new tile and fixtures, a second bathroom added where the house never had one, and bathrooms rebuilt after old piping failed.",
    "Whatever the size, the job starts with a walkthrough where we look at the room, the plumbing behind it and, in an apartment, the building's rules. Then you get one written proposal and schedule.",
   ]),
   ("What's behind the tile.", [
    "In older Queens houses and co-ops, demolition often turns up galvanized supply lines, corroded cast-iron drains, rotted subfloor around the toilet or tub, and wiring that was never meant to be near water. When that happens, we stop, show you what we found and give you the cost and schedule impact before anything else is done. Because plumbing, electrical and construction are on one contract, you get one answer instead of three trades pointing at each other.",
    "Plumbing is done by licensed New York plumbers, permitted and inspected. Changing or moving drains, valves or fixtures generally needs a permit, and in co-ops and condos the board will also want to approve the work.",
   ]),
   ("Built so it doesn't leak.", [
    "Every wet area gets a waterproofing membrane over proper backer board, and the shower pan is flood-tested before any tile goes on. That step is not skipped. Exhaust fans are sized and vented properly, GFCI circuits go in where code requires them, and lighting is planned for the mirror and the shower, not just the ceiling.",
    "From there it's finishes: wall and floor tile, niches and benches, glass enclosures, vanities and medicine cabinets, and fixtures. If you want heated floors, a smart toilet, a lit mirror or moisture-rated ceiling speakers, the circuits and wiring go in during rough-in so they're ready before tile.",
   ]),
   ("Accessible and walk-in showers.", [
    "Curbless walk-in showers, grab bars on solid blocking, handheld showerheads and comfort-height toilets make a bathroom work for the long term, whether you are planning ahead or adapting a home for a family member. Converting a tub to a curbless shower means moving the drain and valve, which needs a licensed plumber and a permit; we handle both.",
   ]),
  ],
  includes=["Full demolition and waterproofing", "Tub-to-shower and walk-in shower conversions", "Wall and floor tile, niches and benches", "Vanities, medicine cabinets and mirrors", "Licensed plumbing, permitted and inspected", "Replacing old supply and drain lines", "Exhaust fans, GFCI and lighting", "Heated floors and accessible features"],
  faq=[
   ("How long does a bathroom renovation take in Queens?", "A straightforward full-bathroom gut renovation typically takes a few weeks of on-site work once materials are in hand. Co-op approvals or custom items can add time before work starts. You get a written schedule with the proposal."),
   ("Can you convert my tub to a walk-in shower?", "Yes. We remove the tub, move the drain and valve as needed, waterproof the new shower pan and walls, and finish with tile and glass. It's one of our most common bathroom projects."),
   ("Do I need a permit for a bathroom renovation?", "Often, when plumbing is moved or added or circuits change. Our licensed plumbers and electricians file their own permits. Replacing a fixture in the same place often doesn't need one."),
   ("Can you add a second bathroom to my house?", "Often, yes, depending on where the drain and vent can run. We look at the plumbing path at the walkthrough and tell you what's possible."),
   ("How do you prevent leaks?", "A waterproofing membrane over proper backer board in every wet area, and a flood test of the shower pan before tile goes on."),
  ],
  gallery=["blue-subway-bath", "walk-in-glass-shower", "vanity-wainscot", "black-white-smart-bath", "hex-niche-bath", "subway-tub-surround", "condo-bath-glass-shower", "greek-key-shower"],
  related=["bathrooms", "plumbing", "gut-renovations"],
  reads=[("Bathtub to shower conversion", "/blog/bathtub-to-shower-conversion-nyc/"), ("Accessible bathroom renovation", "/blog/accessible-bathroom-renovation-nyc/"), ("Gut renovation in Queens", "/blog/gut-renovation-queens/")],
  areas=[("Astoria", "/areas/queens/astoria/"), ("Long Island City", "/areas/queens/long-island-city/"), ("All of Queens", "/areas/queens/")],
 ),
 dict(
  path="/services/bathrooms/brooklyn/", svc="bathrooms",
  title="Bathroom Remodeling in Brooklyn",
  seo_title="Bathroom Remodeling in Brooklyn | One Build NYC",
  desc="Bathroom remodeling in Brooklyn brownstones, rowhouses, lofts and condos: walk-in showers, tile, new plumbing and licensed trades. (888) 781-7547.",
  kicker="Bathrooms · Brooklyn", hero="zellige-bath-freestanding-tub",
  lead="Bathroom renovations for Brooklyn brownstones, rowhouses, lofts and apartments, with licensed plumbing and proper waterproofing.",
  area=["Brooklyn"],
  sections=[
   ("Brooklyn bathrooms are rarely square.", [
    "In a brownstone or rowhouse, the bathroom was often squeezed in long after the house was built. Floors slope, walls are out of plumb, and the drain runs wherever someone could fit it. Lofts have the opposite problem: plenty of space, but the plumbing is far from where you want the shower. Newer condos are straightforward to build in, but the building has its own rules.",
    "We start with a walkthrough of the room and the plumbing behind and below it. Then you get one written proposal, broken out by trade, and a schedule.",
   ]),
   ("Adding a bathroom to a brownstone or rowhouse.", [
    "A common job in older houses is adding a bathroom on a floor that never had one. What decides it is the drain: how far the new toilet and shower are from the main stack, how the vent gets to the roof, and whether the joists can take the pipe without being cut too deep. Stacking the new bath above an existing bath or kitchen usually keeps the job simpler and cheaper.",
    "Our licensed plumbers look at that path before anyone draws the tile. Adding or moving plumbing needs a permit, and they file it under their own license.",
   ]),
   ("What we find when the walls open.", [
    "Galvanized supply lines that choke the water pressure, cast-iron drains near the end of their life, soft subfloor around the toilet, and wiring that was extended instead of replaced. When something turns up, we stop, show you, and price the fix before the work continues. With plumbing, electrical and construction on one contract, you get one answer.",
    "Floors get leveled before tile. In an old house that step decides whether the shower drains and whether the tile stays flat.",
   ]),
   ("Built to stay dry.", [
    "Every wet area gets a waterproofing membrane over proper backer board, and the shower pan is flood-tested before tile goes on. That matters even more in a house where the room below is your own living room, or your tenant's. Fans are vented outside where the building allows it, and GFCI circuits go in where code requires them.",
    "Then the finishes: tile, niches, glass, vanities, fixtures and lighting at the mirror. Heated floors, a lit mirror or a smart toilet are wired during rough-in, so nothing gets opened twice.",
   ]),
  ],
  includes=["Full demolition and waterproofing", "Walk-in showers and tub-to-shower conversions", "New bathrooms added to upper or garden floors", "Floor leveling and subfloor repair", "Wall and floor tile, niches and benches", "Licensed plumbing, permitted and inspected", "Replacing old supply and drain lines", "Exhaust fans, GFCI, lighting and heated floors"],
  faq=[
   ("How long does a bathroom remodel take in Brooklyn?", "A straightforward full-bathroom gut usually takes a few weeks of on-site work once materials are in hand. Adding a new bathroom, leveling floors or waiting on co-op approval takes longer. You get a written schedule with the proposal."),
   ("How much does a bathroom remodel cost in Brooklyn?", "On our jobs, a bathroom gut remodel with basic finishes starts at about $15,000 to $25,000. Larger rooms, custom tile, moved plumbing or a new bathroom cost more. Your price comes from a walkthrough and a written scope."),
   ("Can you add a bathroom to a brownstone?", "Often, yes. It depends on how the drain and vent can reach the existing stack. We check that path at the walkthrough and tell you what's possible before you spend money on a design."),
   ("Do I need a permit to remodel a bathroom in Brooklyn?", "Usually when plumbing is moved or added or circuits change. Our licensed plumbers and electricians file their own permits. Replacing a fixture in the same place often doesn't need one."),
   ("Do I need Landmarks approval for a bathroom?", "Interior work in a historic district can still need a Landmarks permit when the job also needs a Department of Buildings permit. We check your address early so the time is in the schedule."),
  ],
  gallery=["zellige-bath-freestanding-tub", "zellige-double-vanity", "grid-glass-shower-farmhouse-sink", "green-tile-pebble-shower", "brass-zellige-bathroom", "greek-key-shower", "soaking-tub", "hex-floor-tile"],
  related=["bathrooms", "plumbing", "gut-renovations"],
  reads=[("NYC bathroom renovation cost", "/blog/nyc-bathroom-renovation-cost/"), ("Permits for a bathroom remodel", "/blog/permits-for-bathroom-remodel-nyc/"), ("Walk-in shower remodels", "/blog/walk-in-shower-remodel-nyc/")],
  areas=[("Park Slope", "/areas/brooklyn/park-slope/"), ("Brooklyn Heights", "/areas/brooklyn/brooklyn-heights/"), ("Williamsburg", "/areas/brooklyn/williamsburg/"), ("All of Brooklyn", "/areas/brooklyn/")],
 ),
]
