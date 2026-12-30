#!/usr/bin/env python3
"""Generates the One Build NYC static site. Run: python3 _build/build.py
Edit content in this file, rerun, commit. Output goes to the repo root."""
import os, json, html, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content_seo import FAQS, AREAS_LIST, SVC_FAQS, HOME_FAQ, PLANNING_FAQS, BORO_SVC, BORO_SVC_LABEL, BORO_SVC_READ
from content_blog import POSTS
from content_hoods import HOODS, GALLERY as HOOD_GALLERY, COOP_FAQ
from content_posts_md import load_md_posts
from content_landing import LANDINGS
POSTS = sorted(POSTS + load_md_posts(), key=lambda x: x["date"], reverse=True)

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DOMAIN = "https://onebuildnyc.com"
PHONE_DISPLAY = "(888) 781-7547"
PHONE_TEL = "8887817547"
EMAIL = "info@onebuildnyc.com"
AREAS = "Manhattan · Brooklyn · Queens · Staten Island · Long Island · Westchester"

def img(name): return f"/images/{name}.jpg"

# ---------------------------------------------------------------- services
SERVICES = [
 dict(slug="renovations", name="Renovations", kicker="Construction & Remodeling",
  title="Whole House Renovation in NYC",
  hero="vaulted-feature-wall",
  short="Apartments, co-ops, condos, brownstones and houses, renovated top to bottom or room by room.",
  intro="Most renovations stall in the gaps between trades. We run every trade from one office, so framing, rough-in, inspections and finishes happen in the right order and nobody waits on anybody.",
  includes=["Design walkthrough and single written scope","Demolition and debris removal","Framing, drywall and taping","Flooring, tile and millwork","Paint and finish carpentry","Additions, decks and paver patios","Licensed plumbing and electrical","Lighting, shades, audio and network planned in"],
  gallery=["oak-stair-runner-iron-railing","double-height-great-room","grid-glass-shower-farmhouse-sink","mirror-tv-linear-fireplace","loft-oak-bookcase-shades","slat-wall-fireplace-speakers","oak-wardrobe-tile-wall","platform-room-pendants","oak-panel-wall-cabinet","walk-in-closet-led","vaulted-framing","vaulted-scaffolding","vaulted-finishes","vaulted-feature-wall","brick-loft-before","brick-loft-kitchen","addition-framing","addition-exterior","addition-interior","composite-deck","deck-paver-patio","paver-patio","protected-job-site"]),
 dict(slug="kitchens", name="Kitchens", kicker="Kitchen Remodeling",
  title="Kitchen Remodeling Contractor in NYC",
  hero="blue-kitchen-wall-opening-peninsula",
  short="Layout, cabinetry, plumbing, appliance circuits and lighting, built as one job.",
  intro="A kitchen touches every trade at once: gas and water lines, dedicated appliance circuits, venting, under-cabinet and scene lighting, and often built-in audio. We plan all of it on day one so the walls only get closed once.",
  includes=["Layout and cabinetry installation","Countertops, backsplash and tile","Sink, dishwasher, gas and water lines","Dedicated appliance circuits and panel work","Recessed, under-cabinet and pendant lighting","Lighting control scenes and keypads","Built-in ceiling speakers","Laundry and pantry build-outs"],
  gallery=["blue-kitchen-wall-opening-peninsula","white-oak-kitchen-quartzite-island","blue-kitchen-range-wall-pendants","white-oak-kitchen-island-pendants","blue-kitchen-peninsula-stools","blue-kitchen-fridge-range-glass-uppers","white-oak-kitchen-wide","blue-kitchen-toe-kick-lighting","blue-kitchen-lit-glass-cabinets","blue-kitchen-galley-window-shade","blue-kitchen-peninsula-stools-front","oak-kitchen-waterfall-island","oak-wet-bar-wine-fridge","condo-kitchen-peninsula-stools","condo-kitchen-open-living","kitchen-rough-in-blocking","blue-shaker-kitchen-waterfall-peninsula","white-slab-kitchen-peninsula","white-slab-kitchen-front","white-shaker-pantry-wall","glass-house-kitchen","gray-shaker-kitchen","white-shaker-kitchen","brick-loft-kitchen","beamed-kitchen","kitchen-laundry-after","brick-loft-before"]),
 dict(slug="bathrooms", name="Bathrooms", kicker="Bathroom Remodeling",
  title="Bathroom Remodeling Contractor in NYC",
  hero="zellige-bath-freestanding-tub",
  short="Full gut to finish: tile, fixtures, glass, lighting and ventilation.",
  intro="From compact co-op baths to marble primary suites, we take bathrooms down to the studs and rebuild them with licensed plumbing, proper waterproofing and lighting that actually works at the mirror.",
  includes=["Full demolition and waterproofing","Walk-in showers, tubs and glass enclosures","Wall and floor tile, niches and benches","Vanities, medicine cabinets and mirrors","Licensed plumbing and fixture installation","Vanity, shower and recessed lighting","Exhaust fans and GFCI circuits","Smart toilets, heated floors and in-ceiling speakers"],
  gallery=["condo-bath-glass-shower","condo-bath-floating-vanity","grid-glass-shower-farmhouse-sink","green-tile-pebble-shower","wall-hung-sink-tile-mirror-cedar","sky-ceiling-led-bathroom","black-gold-powder-room","greek-key-tile-thermostat","zellige-bath-freestanding-tub","zellige-double-vanity","double-vanity-marble-shower","marble-shower","brass-zellige-bathroom","onyx-shower-sauna","black-white-smart-bath","greek-key-shower","walk-in-glass-shower","black-fixture-tub","hex-niche-bath","hex-niche-bath-2","hex-floor-tile","double-vanity-sconces","blue-subway-bath","soaking-tub","vanity-wainscot","subway-tub-surround","round-mirror-bath","octagon-floor-bath","subway-shelves-shower","subway-window-shower","patterned-floor-tile"]),
 dict(slug="gut-renovations", name="Gut Renovations", kicker="Full Gut Renovations",
  title="Gut Renovations in NYC",
  hero="vaulted-framing",
  short="Apartments, brownstones, lofts and houses, rebuilt from the studs out.",
  intro="A gut renovation is where coordination matters most. With the walls open, plumbing, electrical and low-voltage go in together, get inspected together, and are documented before anything is closed up.",
  includes=["Demolition down to the structure","New framing and layout changes","Plumbing supply, drain and venting rough-in","New panel, circuits and lighting rough-in","Low-voltage, network and speaker pre-wire","Insulation, drywall and finishes","Permits, filings and inspections","Final commissioning and walkthrough"],
  gallery=["blue-kitchen-wall-opening-peninsula","brownstone-gut-spray-foam-bay-window","brownstone-hallway-rough-in","panel-rough-in-steel-studs","kitchen-rough-in-blocking","basement-theater-framing","high-rise-prewire-protected","zellige-bath-freestanding-tub","oak-wardrobe-tile-wall","walk-in-closet-led","vaulted-framing","brownstone-rough-in","steel-stud-rough-in","framing-rough-in","ceiling-rough-in","drywall-low-voltage","vaulted-scaffolding","vaulted-finishes","vaulted-feature-wall","kitchen-laundry-after","protected-job-site"]),
 dict(slug="plumbing", name="Plumbing", kicker="Licensed Plumbers",
  title="Licensed Plumbing in NYC",
  hero="mechanical-room-water-heater-furnace",
  short="Licensed in New York. Kitchen and bath rough-in, fixtures, gas and water heaters.",
  intro="Our plumbing is done by licensed New York plumbers, permitted and inspected. Because they work on the same schedule as the rest of the crew, rough-in is finished before tile and drywall, not squeezed in after.",
  includes=["Kitchen and bathroom rough-in","Supply and drain line replacement","Shower valves, tubs and fixtures","Gas lines for ranges and appliances","Water heaters","Washer and laundry hookups","Permits and DOB filings","Leak repairs and upgrades"],
  gallery=["mechanical-room-water-heater-furnace","basement-furnace-mechanical-room","hydronic-manifold-pumps","wall-hung-navien-units","zellige-double-vanity","framing-rough-in","marble-shower","onyx-shower-sauna","walk-in-glass-shower","black-fixture-tub","greek-key-shower","soaking-tub","subway-window-shower","kitchen-laundry-after"]),
 dict(slug="electrical", name="Electrical", kicker="Licensed Electricians",
  title="Licensed Electricians in NYC",
  hero="twin-panels-labeled-circuits",
  short="Licensed in New York. Panels, circuits, lighting, dedicated lines and permits.",
  intro="Licensed New York electricians handle panels, new circuits and every line that feeds the lighting, shades and AV, so power and control are designed as one system instead of patched together.",
  includes=["Panel upgrades and new circuits","Dedicated lines for appliances and equipment","Recessed, track and cove lighting","Lighting control and dimming panels","Shade power and motor circuits","Outdoor and landscape lighting power","EV charger circuits","Permits, filings and inspections"],
  gallery=["twin-panels-labeled-circuits","commercial-panel-labeled","panel-emt-conduit-cmu","panel-rough-in-wood-studs","lutron-dimming-panels-closet","stair-step-lights-install","shade-power-panels","electrical-panel-drivers","panel-rough-in-steel-studs","camera-conduit-brick","ceiling-rough-in","gallery-lighting","framing-rough-in"]),
 dict(slug="smart-home", name="Smart Home", kicker="Licensed Automation & Low Voltage",
  title="Smart Home Pre-Wire During Renovation in NYC",
  hero="walnut-media-wall",
  short="Lighting, shades, audio, video, network and cameras, on one control system.",
  intro="One Build runs the wiring, power and rack space while the walls are open: whole-home Wi-Fi and network, multi-room audio, video, cameras, lighting and shades. Our sister company, NYC Shades & Lights, then installs and programs the system, so everything works from one app and a few clean keypads.",
  includes=["Whole-home Wi-Fi and network","Equipment racks and structured wiring","Multi-room audio and video","Lighting and shade integration","Security cameras","Keypads, remotes and app control","Pre-wire during construction","Programming and owner training"],
  gallery=["game-room-tv-soundbar","drop-down-projection-screen-living-room","lutron-keypads-four-gang","luxul-structured-media-enclosure","structured-media-panel-basement","ceiling-tv-lift-install","window-niche-sonos-arc","lutron-scene-keypad","video-intercom-door","living-room-tv-cellular-shades","projector-ceiling-speakers","greek-key-tile-thermostat","slat-wall-fireplace-speakers","lighting-keypad-gang","loft-shades-three-windows","waterfront-bedroom-blackout","terrace-slider-shade","fireplace-tv-vaulted","drop-screen-river-view","savant-remote","high-rise-bedroom-tv","loft-ceiling-speakers","condo-shades-track-lighting","walnut-media-wall","dual-equipment-racks","equipment-rack","cable-headend-rack","corner-cameras-conduit","fireplace-tv-after","media-wall-before","primary-suite-shades","shade-power-panels","dining-room"]),
 dict(slug="window-treatments", name="Window Treatments", kicker="Motorized Shades",
  title="Shade Pockets & Shade Wiring During Renovation in NYC",
  hero="primary-suite-shades",
  short="Motorized roller, Roman and blackout shades, recessed and wired during construction.",
  intro="The cleanest shades are planned before the ceiling closes: recessed pockets, power where it belongs, and fabrics chosen in the room. One Build frames the pockets and runs the wiring. Our sister company, NYC Shades & Lights, handles selections, measuring, installation and programming.",
  includes=["Motorized roller and Roman shades","Blackout and solar fabrics","Drapery and track systems","Recessed shade pockets","Shade power panels and wiring","Keypad, app and schedule control","Fabric selection on site","Programming and scenes"],
  gallery=["terrace-solar-shades-manhattan","brooklyn-bedroom-shades-raised","terrace-door-shade-living-room","ceiling-shade-pocket-solar","brooklyn-bedroom-blackout-shades","living-room-shades-lowered-evening","loft-shades-built-ins-wide","waterfront-bedroom-view","loft-shades-wide-floor","shade-sill-light-line","penthouse-river-view-shades","dining-room-shades-track-lighting","shade-pocket-ceiling-open","shade-pocket-motor-lead","living-room-tv-cellular-shades","loft-oak-bookcase-shades","loft-shades-three-windows","gable-window-shades-drapery","waterfront-bedroom-blackout","loft-recessed-shade-pocket","loft-shade-side-channel","shade-hembar-brush-seal","loft-sheer-arched-windows","waterfront-bedroom-shades-half","terrace-slider-shade","loft-blackout-evening","bay-window-shades-after","condo-shades-track-lighting","shade-install-high-rise","edison-chandelier-shades","primary-suite-shades","bay-window-shades-before","shade-selections","addition-interior","shade-power-panels"]),
 dict(slug="lighting-control", name="Lighting Control", kicker="Lighting & Control",
  title="Lighting Rough-In & Control Wiring for NYC Renovations",
  hero="gallery-lighting",
  short="Dimming, scenes and keypads, with track, cove and landscape lighting.",
  intro="Good lighting is designed with the room, not added after. One Build lays out the fixtures and runs the circuits. Our sister company, NYC Shades & Lights, installs the Lutron controls and programs the scenes, so one button sets the whole space.",
  includes=["Lighting layout and fixture selection","Recessed, track and cove lighting","Dimming panels and keypads","Scenes, schedules and app control","Landscape and step lighting","Art and gallery lighting","Integration with shades and AV","Programming and fine-tuning"],
  gallery=["lutron-keypads-four-gang","homeworks-qs-processor-panel","lutron-dimming-panels-closet","stair-step-lights-finished","monorail-track-kitchen","lutron-scene-keypad-closeup","lutron-scene-keypad","lighting-keypad-gang","platform-room-pendants","walk-in-closet-led","gallery-lighting","brick-stair-step-lights","lit-oak-shelving","cabinet-led-install","condo-shades-track-lighting","edison-chandelier-shades","led-accent-theater","dimming-panel","electrical-panel-drivers","led-wall-lounge","patio-lighting-rendering","beamed-kitchen"]),
 dict(slug="home-theater", name="Home Theater", kicker="Home Theater & Media Rooms",
  title="Home Theater Room Construction in NYC",
  hero="private-theater",
  short="Dedicated theaters, media walls, LED walls and lounges, built around the system.",
  intro="One Build builds the room: framing for the screen and speakers, dedicated circuits, acoustic treatment and lighting. Our sister company, NYC Shades & Lights, installs and calibrates the audio and video. From a clean media wall to a full LED-wall lounge.",
  includes=["Dedicated theaters and media rooms","Projection screens and large-format displays","LED video walls","In-wall and in-ceiling surround audio","Acoustic treatment and seating layout","Lighting scenes and blackout shades","Concealed wiring and equipment racks","Calibration and one-remote control"],
  gallery=["mirror-tv-linear-fireplace","tv-niche-soundbar-flush","ceiling-tv-lift-install","projector-ceiling-speakers","basement-theater-framing","tv-niche-drywall-prewire","homeworks-qs-processor-panel","luxul-structured-media-enclosure","lutron-dimming-panels-closet","slat-wall-fireplace-speakers","private-theater","drop-screen-river-view","led-accent-theater","projector-media-room","fireplace-tv-sunlight","theater-seats-screen","theater-riser-seating","audio-listening-room","projector-install","theater-speaker-backboxes","theater-wall-prep","speaker-backbox-framing","led-wall-lounge","led-theater-lounge","walnut-media-wall","fireplace-tv-after","media-wall-after","lounge-bar"]),
 dict(slug="led-walls", name="LED Walls", kicker="LED Video Walls", extra=True,
  title="LED Wall Framing, Power & Build-Out in NYC",
  hero="led-wall-lounge",
  short="Fine-pitch LED walls for theaters, lounges, retail and event spaces, framed, powered and processed properly.",
  intro="An LED wall is a structure, a power load and a video system at the same time. One Build builds the support and framing and runs the dedicated circuits. Our sister company, NYC Shades & Lights, mounts and aligns the cabinets, then sets up the processor, scaling and color so the image holds up from the front row and the back of the room.",
  includes=["Pixel pitch and viewing-distance planning","Structural framing, mounts and bezel trim","Dedicated circuits and power distribution","Seam alignment and cabinet calibration","Video processor setup and mapping","Multi-wall sync and content playback","Lighting and audio integrated with the wall","Serviceable access and spare modules"],
  gallery=["led-wall-cabinets-back","led-wall-lounge","led-theater-lounge","lounge-bar","glass-cantilever-stair","private-theater","equipment-rack","electrical-panel-drivers"]),
 dict(slug="commercial", name="Commercial", kicker="Commercial Build-Outs & AV", extra=True,
  title="Commercial Build-Outs & AV in NYC",
  hero="boardroom-av",
  short="Retail, offices, restaurants, dispensaries and houses of worship: construction, power and technology from one team.",
  intro="Commercial spaces open on a date, not when the trades finish arguing. We build out the space, run the power, and install the systems the business runs on: network and Wi-Fi, cameras, conference rooms, background music, displays, LED walls and live streaming, all handed over tested and documented.",
  includes=["Interior build-outs and renovations","Licensed electrical and plumbing","Network, Wi-Fi and structured cabling","Security cameras and remote viewing","Conference rooms and video calling","Background music and paging","Digital signage, displays and LED walls","Live streaming and broadcast for churches and events"],
  gallery=["video-intercom-door","boardroom-av","digital-pricing-displays","slat-wall-camera-monitor","slat-wall-install","display-wall-install","conference-displays","conference-projection","corner-cameras-conduit","camera-conduit-brick","cable-headend-rack","lounge-bar","led-wall-lounge","led-theater-lounge","electrical-panel-drivers"]),
]
CORE_SLUGS = ["renovations", "kitchens", "bathrooms", "gut-renovations", "plumbing", "electrical", "commercial"]
SYSTEM_SLUGS = ["smart-home", "window-treatments", "lighting-control", "home-theater", "led-walls"]
CORE_SERVICES = [x for k in CORE_SLUGS for x in SERVICES if x["slug"] == k]
SYSTEM_SERVICES = [x for k in SYSTEM_SLUGS for x in SERVICES if x["slug"] == k]
SVC = {s["slug"]: s for s in SERVICES}

ALT = {
 "brownstone-gut-spray-foam-bay-window":"Gutted brownstone parlor with spray-foam insulation, new bay windows and steel ceiling framing",
 "brownstone-hallway-rough-in":"Brownstone hallway at rough-in with steel studs, new circuits and low-voltage runs before drywall",
 "kitchen-rough-in-blocking":"Kitchen at rough-in with moisture-resistant board, cabinet blocking and island framing",
 "grid-glass-shower-farmhouse-sink":"Bathroom with black grid glass shower, geometric tile and a wall-hung farmhouse sink",
 "wall-hung-sink-tile-mirror-cedar":"Wall-hung farmhouse sink under a hand-painted tile mirror with linear sconces on cedar walls",
 "green-tile-pebble-shower":"Glass shower with green glazed tile, a recessed niche, pebble floor and linear drain",
 "double-height-great-room":"Double-height great room with steel columns, slat wall fireplace and clerestory windows",
 "game-room-tv-soundbar":"Game room TV and soundbar mounted between windows above a shuffleboard table",
 "brooklyn-bedroom-blackout-shades":"Blackout roller shades lowered in a Brooklyn bedroom with black fascia",
 "brooklyn-bedroom-shades-raised":"Motorized roller shades half raised over tall bedroom windows with a rooftop view",
 "terrace-door-shade-living-room":"Wide motorized shade over a terrace door with a matching shade on the side window",
 "living-room-shades-lowered-evening":"Living room with both motorized shades lowered for privacy",
 "terrace-solar-shades-manhattan":"Three solar roller shades over floor-to-ceiling glass facing a Manhattan terrace",
 "ceiling-shade-pocket-solar":"Solar shades dropping from a recessed ceiling pocket along a window wall",
 "drop-down-projection-screen-living-room":"Motorized projection screen lowered in front of walnut built-ins in a downtown living room",
 "lutron-keypads-four-gang":"Lutron dimmers and four-button scene keypads ganged in one wallplate",
 "waterfront-bedroom-view":"Waterfront bedroom with motorized shades fully raised to the marina view",
 "shade-sill-light-line":"Roller shade hem resting at the sill with a fine line of daylight",
 "loft-shades-built-ins-wide":"Loft with three motorized roller shades set to matched height above built-in cabinetry",
 "loft-shades-wide-floor":"Loft with motorized shades lowered over a platform window seat and oak built-ins",
 "structured-media-panel-basement":"Structured media enclosure with patch panel, network switch, coax splitters and surge protection",
 "ceiling-tv-lift-install":"Motorized ceiling TV lift during install, with the TV lowered from its ceiling housing",
 "lutron-dimming-panels-closet":"Two Lutron dimming panels in an equipment closet with home runs dressed and tied",
 "luxul-structured-media-enclosure":"Structured media enclosure with a Luxul switch, modem, coax distribution and dressed Cat6",
 "sky-ceiling-led-bathroom":"Bathroom with a sky-print stretch ceiling, LED cove lighting and a frameless corner shower",
 "dining-room-shades-track-lighting":"Corner dining room with motorized solar shades, monorail track lighting and a wall-mounted TV",
 "monorail-track-kitchen":"Monorail track lighting run along kitchen cabinetry in a high-rise apartment",
 "mirror-tv-linear-fireplace":"Mirror TV framed above a linear gas fireplace with in-ceiling speakers",
 "homeworks-qs-processor-panel":"Lutron HomeWorks QS processor panel with labeled control links and interfaces",
 "penthouse-river-view-shades":"Penthouse living room with floor-to-ceiling windows and recessed shade pockets",
 "window-niche-sonos-arc":"Recessed shade pocket and soundbar built into a window wall niche",
 "tv-niche-soundbar-flush":"TV recessed into a wall niche with the soundbar flush below",
 "stair-step-lights-install":"Stair step lights mid-install, with boxes and trims going in along the stringer",
 "stair-step-lights-finished":"Finished stair with recessed step lights along a carpeted staircase",
 "lutron-scene-keypad-closeup":"Close-up of an engraved Lutron scene keypad with Welcome and House Off buttons",
 "white-slab-kitchen-peninsula":"High-rise kitchen with a waterfall marble-look peninsula, flush white cabinetry and paneled refrigerator",
 "white-slab-kitchen-front":"White flat-panel kitchen with wall ovens, slab backsplash and induction cooktop",
 "led-wall-cabinets-back":"LED video wall cabinets mounted on the frame with receiving cards and power wired before the modules go on",
 "shade-pocket-ceiling-open":"Ceiling opened above a loft window to frame a recessed shade pocket",
 "shade-pocket-motor-lead":"Recessed shade pocket closed in, with the motor lead ready at the side channel",
 "living-room-tv-cellular-shades":"Living room with a wall-mounted TV, soundbar, track lighting and cellular shades",
 "loft-shade-pockets-cut":"Loft ceiling cut open above three windows for recessed shade pockets",
 "projector-ceiling-speakers":"Ceiling-mounted Epson projector between in-ceiling speakers",
 "tv-niche-drywall-prewire":"Recessed TV niche taped and finished, with low-voltage cable coiled at the mount location",
 "basement-theater-framing":"Basement theater framing with a Sonance in-wall subwoofer template and cable pulled overhead",
 "video-intercom-door":"Akuvox video intercom with keypad and card reader installed at an entry door",
 "lutron-scene-keypad":"Lutron Pico dimmers beside an engraved scene keypad for Welcome, Guests, Kitchen and House Off",
 "black-gold-powder-room":"Bathroom with a white lacquer vanity, lit mirror, black and white tile and gold accents",
 "greek-key-tile-thermostat":"Smart thermostat and switch above black tile with a gold Greek key border",
 "white-shaker-pantry-wall":"White shaker pantry wall with glass uppers, quartz counter and built-in microwave",
 "lighting-keypad-gang":"Four-gang lighting control station with dimmers and scene keypads",
 "loft-oak-bookcase-shades":"Built-in oak bookcase and floating desk beside loft windows with roller shades",
 "hydronic-manifold-pumps":"Hydronic heating manifold with zone circulator pumps and isolation valves",
 "wall-hung-navien-units":"Three wall-hung Navien units on a mechanical room wall",
 "high-rise-prewire-protected":"High-rise apartment protected during finish work, with speaker openings cut in the ceiling",
 "slat-wall-fireplace-speakers":"Wood slat fireplace wall with in-wall speakers, sconces and a recessed TV box",
 "gable-window-shades-drapery":"Motorized roller shades under drapery on tall gable windows in a living room",
 "waterfront-bedroom-shades-open":"Bedroom roller shade raised to a waterfront view",
 "waterfront-bedroom-shades-half":"Motorized roller shades partly lowered on two bedroom windows",
 "waterfront-bedroom-blackout":"Blackout roller shades fully closed in a bedroom",
 "loft-shade-side-channel":"Recessed side channel beside a tall loft window, keeping the shade edge sealed",
 "loft-shade-channel-pendant":"Shade side channel built flush into a deep loft window return",
 "loft-recessed-shade-pocket":"Shade pocket recessed into the ceiling above a loft window",
 "loft-shades-three-windows":"Three motorized roller shades half lowered over a built-in window bench",
 "shade-hembar-brush-seal":"Roller shade hem bar with a brush seal closing the gap at the sill",
 "loft-blackout-evening":"Loft with all roller shades closed in the evening",
 "loft-shades-half-down":"Roller shades lowered to different heights across a loft wall",
 "loft-sheer-arched-windows":"Sheer roller shades over arched windows beside a raised oak platform",
 "walk-in-closet-led":"Walk-in closet with built-in cabinetry and LED shelf lighting",
 "oak-panel-wall-cabinet":"Oak-paneled wall with flush cabinet doors and a network niche",
 "terrace-slider-shade":"Large terrace sliding window with a ceiling-recessed roller shade",
 "platform-room-pendants":"Raised oak platform with a backlit bench wall and two pendants",
 "oak-wardrobe-tile-wall":"Oak wardrobe, floating shelves and a glazed brick tile wall",
 "zellige-bath-freestanding-tub":"Primary bath with a freestanding tub, glass shower and zellige tile vanity wall",
 "zellige-double-vanity":"Floating oak double vanity with marble top, wall-mounted faucets and lit mirrors",
 "brass-zellige-bathroom":"Bathroom with brass shower enclosure, blue zellige tile and marble double vanity",
 "electrical-panel-drivers":"Electrical panel with labeled circuits next to lighting drivers",
 "panel-rough-in-wood-studs":"New electrical panel with armored cable home runs, wired and dressed before drywall",
 "panel-rough-in-steel-studs":"Electrical panel rough-in in a steel-stud wall with new circuits ready to terminate",
 "glass-cantilever-stair":"Cantilevered glass stair over a backlit agate floor",
 "onyx-shower-sauna":"Onyx-tiled shower beside an infrared sauna",
 "shade-power-panels":"Four labeled shade power panels mounted over a wireway",
 "brick-loft-before":"Brick loft mid-build with millwork going in under the arches",
 "gallery-lighting":"Gallery room with track lighting, cove lighting and a skylight",
 "led-wall-lounge":"Lounge with LED wall forest scenes in gold frames over a backlit agate floor",
 "led-theater-lounge":"Theater lounge facing the main LED wall",
 "blue-kitchen-galley-window-shade":"Renovated galley kitchen with navy lower cabinets, glass tile backsplash and quartz peninsula",
 "blue-kitchen-wall-opening-peninsula":"Wall opened between kitchen and living room with a waterfall quartz peninsula",
 "blue-kitchen-fridge-range-glass-uppers":"Navy and gray shaker kitchen with stainless appliances and glass-front upper cabinets",
 "blue-kitchen-range-wall-pendants":"Range wall with blue glass backsplash, lit glass cabinets and two blue pendants",
 "blue-kitchen-lit-glass-cabinets":"Kitchen seen through the new wall opening with lit glass-front cabinets",
 "blue-kitchen-toe-kick-lighting":"Kitchen with under-cabinet and toe-kick LED lighting on a large porcelain floor",
 "blue-kitchen-peninsula-stools":"Waterfall quartz peninsula with counter stools and toe-kick lighting",
 "blue-kitchen-peninsula-stools-front":"Front view of the quartz peninsula and stools in the opened-up kitchen",
 "white-oak-kitchen-quartzite-island":"White oak kitchen with dark island, quartzite countertop and pot filler",
 "white-oak-kitchen-island-pendants":"Large kitchen island with chrome pendants and clerestory windows",
 "white-oak-kitchen-wide":"Wide view of a white oak kitchen with double wall ovens and quartzite island",
 "twin-panels-labeled-circuits":"Two new electrical panels with every circuit labeled",
 "commercial-panel-labeled":"Commercial electrical panel with labeled HVAC, lighting and receptacle circuits",
 "panel-emt-conduit-cmu":"New electrical panel fed by EMT conduit on a block wall",
 "basement-furnace-mechanical-room":"High-efficiency furnace and ductwork in a finished mechanical room",
 "mechanical-room-water-heater-furnace":"Mechanical room with new water heater, gas piping and furnace",
 "oak-stair-runner-iron-railing":"White oak staircase with runner, iron balusters and paneled wall",
 "glass-house-kitchen":"Modern kitchen with waterfall island and floor-to-ceiling glass",
 "addition-interior":"Bright addition interior with tall black-framed windows",
 "addition-exterior":"Sheathed addition with new windows on a gambrel-roof house",
 "brick-loft-kitchen":"Finished loft kitchen with skylight, planters and TV on painted brick",
 "walnut-media-wall":"Walnut media wall with recessed TV niche and soundbar",
 "equipment-rack":"Equipment rack wired and labeled inside a wall closet",
 "private-theater":"Dedicated home theater with projection screen and leather seating",
 "vaulted-framing":"Vaulted room in open framing with new windows",
 "framing-rough-in":"Contractor measuring inside new framing with plumbing lines run",
 "ceiling-rough-in":"Open joist ceiling with ductwork and speaker brackets during rough-in",
 "protected-job-site":"Bedroom floor covered in protection during finish work",
 "fireplace-tv-after":"Art-mode TV and soundbar over a restored marble mantel",
 "fireplace-tv-before":"Open recessed box and mount brackets above a marble mantel",
 "shade-selections":"Shade fabric swatches held up to a window during selections",
 "lounge-bar":"Lounge bar with banquettes, slatted walls and LED-lit displays",
 "dimming-panel":"Lighting control dimming panel wired inside an enclosure",
 "media-wall-before":"In-wall speakers and low-voltage plates set before the display",
 "vaulted-scaffolding":"Scaffolding in a vaulted room for drywall and ceiling work",
 "vaulted-finishes":"Drywalled vaulted room seen from the loft, finishes underway",
 "vaulted-feature-wall":"Vaulted great room with a finished wood slat wall over the fireplace",
 "paver-patio":"New paver patio with stone steps and retaining wall",
 "patio-lighting-rendering":"Design rendering of the patio at night with step and landscape lighting",
 "media-wall-after":"Finished media wall with TV over a low credenza",
 "beamed-kitchen":"Beamed kitchen and living room with a working fireplace",
 "dining-room":"Formal dining room with flush-mounted TV and ceiling speakers",
 "primary-suite-shades":"Corner bedroom with Roman shades and a pop-up TV cabinet",
 "marble-shower":"Carrara marble shower with linear drain and lit niche",
 "hex-niche-bath-2":"Full bath with tub, hex mosaic niche and vanity",
 "deck-paver-patio":"Raised deck and stairs over a new gray paver patio",
 "composite-deck":"New composite deck with white railings over a lawn",
 "octagon-floor-bath":"Subway tile tub apron with octagon mosaic floor",
 "black-fixture-tub":"Marble-look tile tub surround with matte black fixtures and niche",
 "blue-subway-bath":"Bath with subway tile tub, niche and pale blue walls",
 "walk-in-glass-shower":"Walk-in glass shower beside a white floating vanity",
 "patterned-floor-tile":"Black patterned porcelain floor tile",
 "double-vanity-marble-shower":"Primary bath with double vanity and marble walk-in shower",
 "hex-niche-bath":"Bath with hex mosaic niche and large hex floor tile",
 "subway-shelves-shower":"Subway tile shower with recessed shelves and tiled window return",
 "double-vanity-sconces":"Double vanity with medicine cabinets and vertical sconces",
 "subway-window-shower":"Floor-to-ceiling subway tile around a shower window",
 "round-mirror-bath":"Beveled subway tile bath with round mirror",
 "hex-floor-tile":"Large gray hexagon floor tile",
 "greek-key-shower":"Rain shower with black and gold Greek key tile band",
 "black-white-smart-bath":"Black and white bath with smart toilet and lit mirror",
 "soaking-tub":"Deep soaking tub with subway tile surround and niche",
 "blue-shaker-kitchen-waterfall-peninsula":"Two-tone shaker kitchen with navy base cabinets, waterfall quartz peninsula and LED toe-kick lighting",
 "kitchen-laundry-after":"Kitchen and laundry with checkerboard floor and stainless appliances",
 "vanity-wainscot":"Vanity with medicine cabinet and subway tile wainscot",
 "subway-tub-surround":"Subway tile tub surround with brushed nickel fixtures",
}
ALT.update({
 "shades-dining-glass":"Motorized roller shades over floor-to-ceiling glass in a concrete dining room",
 "projector-media-room":"Media room with ceiling projector, two large displays and in-ceiling speakers",
 "drop-screen-river-view":"Ceiling-recessed drop-down screen and speaker bar in a riverfront high-rise",
 "drop-screen-install":"Speaker bar and recessed screen housing installed in a high-rise living room",
 "savant-remote":"Savant handheld remote in its charging dock",
 "cabinet-led-install":"LED strip lighting being installed in oak shelving",
 "lit-oak-shelving":"Oak shelving with concealed LED lighting",
 "digital-pricing-displays":"Three wall-mounted displays for digital pricing in a commercial space",
 "display-wall-install":"Display mounts and cameras installed on a stone wall in a commercial facility",
 "gray-shaker-kitchen":"Gray shaker kitchen with marble counters, range alcove and under-shelf lighting",
 "addition-framing":"Addition framed with new Andersen windows and sheathing",
 "brick-stair-step-lights":"Brick stair wall with recessed step lights during finishing",
 "fireplace-tv-vaulted":"Vaulted great room with a TV and soundbar over a fluted black stone fireplace",
 "fireplace-tv-sunlight":"Media wall over a linear fireplace in afternoon light",
 "speaker-backbox-framing":"In-wall speaker back box installed in framing before drywall",
 "brownstone-rough-in":"Brownstone parlor floor during rough-in with speaker back boxes on exposed brick",
 "dual-equipment-racks":"Two equipment racks with network, audio and camera recorder in a basement",
 "slat-wall-camera-monitor":"Wood slat wall with a camera monitoring display in a retail back office",
 "shade-install-high-rise":"Installer preparing a concrete ceiling for shades in a high-rise corner unit",
 "steel-stud-rough-in":"Steel stud framing with low-voltage and electrical rough-in in a basement",
 "slat-wall-install":"Crew installing a wood slat wall and TV mount",
 "loft-ceiling-speakers":"Loft with painted timber ceiling, pendant lights and in-ceiling speakers",
 "drywall-low-voltage":"Drywall stage with network and speaker cable pulled to each location",
 "theater-speaker-backboxes":"Theater wall framed with speaker and subwoofer back boxes",
 "theater-wall-prep":"Theater room after drywall with recessed speaker bays and wiring",
 "white-shaker-kitchen":"White shaker kitchen with glass-front uppers, quartz counters and marble mosaic backsplash",
 "dated-kitchen-before":"Dated kitchen before renovation",
 "bay-window-shades-before":"Living room protected during shade installation in a bay window",
 "bay-window-shades-after":"Motorized roller shades across a bay window and living room windows",
 "audio-listening-room":"Listening room with floor-standing, center and in-wall speakers",
 "edison-chandelier-shades":"Edison bulb chandelier and roller shades in a corner high-rise dining room",
 "conference-projection":"Conference room with drop-down projection screen",
 "conference-displays":"Boardroom with three wall displays and a ceiling projector",
 "boardroom-av":"Boardroom with three displays, projector, screen and table connectivity",
 "led-accent-theater":"Home theater with LED accent lighting around the screen and acoustic panels",
 "cable-headend-rack":"Equipment rack with labeled sources for every room",
 "projector-install":"Installer mounting a projector in a media room",
 "theater-riser-seating":"Theater seating on a riser with purple carpet",
 "theater-seats-screen":"Theater seating facing a fixed screen and tower speakers",
 "camera-conduit-brick":"Security camera with conduit on a brick wall",
 "corner-cameras-conduit":"Dome and bullet cameras on a building corner with conduit",
 "condo-shades-track-lighting":"Condo living area with roller shades, track lighting and a wall-mounted TV",
 "high-rise-bedroom-tv":"High-rise bedroom with a wall-mounted TV and soundbar",
})
ALT.update({
 "oak-kitchen-waterfall-island":"Oak slab-front kitchen with a panel-ready refrigerator, stone backsplash and a waterfall stone island",
 "oak-wet-bar-wine-fridge":"Oak wet bar with rounded open end shelves, bowtie inlays, a stone top, brass faucet and built-in wine fridge",
 "condo-kitchen-peninsula-stools":"High-rise condo kitchen with flush white cabinetry, a long stone peninsula and recessed lighting",
 "condo-kitchen-open-living":"Open condo kitchen and living area with large-format dark porcelain floor tile",
 "condo-bath-glass-shower":"Condo shower with marble-look porcelain walls, hex mosaic floor and a frameless glass enclosure",
 "condo-bath-floating-vanity":"Condo bathroom with a floating white vanity, lit mirror cabinet and walk-in glass shower",
 "fluted-pilaster-install":"Fluted wood pilaster going up on a dining room wall, with the sconce box set in place",
 "dining-mural-before":"Dining room wall framed by fluted pilasters, prepped before the mural",
 "dining-mural-after":"Forest landscape mural finished between fluted pilasters and crown molding",
 "kids-room-before":"Kids' bedroom before, with plain painted walls above the chair rail",
 "kids-room-striped-after":"Kids' bedroom after, with striped wallcovering above the chair rail",
})
CAP = {
 "patio-lighting-rendering":"Lighting design rendering",
}

def esc(s): return html.escape(s, quote=True)

# ---------------------------------------------------------------- chrome
FONTS = '<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,400;9..144,500&family=Work+Sans:wght@400;500;600;700;800&display=swap" rel="stylesheet">'

def ld_json():
    data = {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","name":"One Build NYC","legalName":"ISL Progress Inc.",
            "url":DOMAIN,"telephone":"+1-888-781-7547","email":EMAIL,
            "areaServed":["Manhattan","Brooklyn","Queens","Staten Island","Long Island","Westchester"],
            "description":"Design-build renovation company with licensed contractors, plumbers, electricians and automation specialists under one contract.",
            "image":DOMAIN+img("glass-house-kitchen"),"logo":DOMAIN+"/assets/apple-touch-icon.png",
            "hasCredential":{"@type":"EducationalOccupationalCredential","credentialCategory":"license","name":"NYC Home Improvement Contractor License #621290"},
            "knowsAbout":["Co-op and condo renovation","Kitchen remodeling","Bathroom remodeling","Gut renovation","Plumbing","Electrical","Lutron lighting control","Motorized shades","Home theater","Smart home"]}
    return '<script type="application/ld+json">'+json.dumps(data)+'</script>'

def header(active):
    svc_links = "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in CORE_SERVICES) + '<a href="/services/pre-wire-systems/">Pre-Wire &amp; Systems</a>'
    mob_svc = "".join(f'<a class="sub" href="/services/{s["slug"]}/">{s["name"]}</a>' for s in CORE_SERVICES) + '<a class="sub" href="/services/pre-wire-systems/">Pre-Wire &amp; Systems</a>'
    area_links = "".join(f'<a href="/areas/{a["slug"]}/">{a["name"]}</a>' for a in AREAS_LIST)
    mob_area = "".join(f'<a class="sub" href="/areas/{a["slug"]}/">{a["name"]}</a>' for a in AREAS_LIST)
    def cur(k): return ' aria-current="page"' if active == k else ''
    return f'''<a class="skip" href="#main">Skip to content</a>
<header class="site-header"><div class="wrap">
<a class="brand" href="/" aria-label="One Build NYC home"><span class="brand-mark">1</span><span class="brand-text"><b>One Build</b><small>New York</small></span></a>
<nav class="nav" aria-label="Main">
<details class="dd"><summary>Services</summary><div class="dd-menu"><a href="/services/"><b>All services</b></a>{svc_links}</div></details>
<details class="dd"><summary>Areas</summary><div class="dd-menu">{area_links}</div></details>
<a href="/work/"{cur("work")}>Our Work</a>
<a href="/process/"{cur("process")}>Process</a>
<a href="/faq/"{cur("faq")}>FAQ</a>
<a href="/blog/"{cur("blog")}>Blog</a>
<a href="/contact/"{cur("contact")}>Contact</a>
</nav>
<div class="header-cta">
<a class="btn btn-line btn-sm" href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a>
<a class="btn btn-accent btn-sm" href="/contact/">Book a Walkthrough</a>
<details class="menu-toggle"><summary aria-label="Open menu"><svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M3 6h18M3 12h18M3 18h18"/></svg></summary>
<div class="mobile-menu"><a href="/">Home</a><a href="/services/">Services</a>{mob_svc}<a href="/work/">Our Work</a><a href="/process/">Process</a><a href="/faq/">FAQ</a><a href="/blog/">Blog</a><span style="padding:12px 0 4px;font-weight:700">Areas</span>{mob_area}<a href="/contact/">Contact</a><a href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div></details>
</div>
</div></header>'''

def footer():
    svc = "".join(f'<a href="/services/{s["slug"]}/">{s["name"]}</a>' for s in SERVICES)
    areas_f = "".join(f'<a href="/areas/{a["slug"]}/">{a["name"]}</a>' for a in AREAS_LIST)
    return f'''<footer class="site-footer"><div class="wrap">
<div class="cols">
<div class="foot-brand"><a class="brand" href="/"><span class="brand-mark">1</span><span class="brand-text"><b>One Build</b><small>New York</small></span></a>
<p style="margin:18px 0 0;max-width:300px">Licensed contractors, plumbers, electricians and automation specialists. One contract, one crew, one schedule.</p></div>
<div><h4>Services</h4>{svc}</div>
<div><h4>Areas</h4>{areas_f}</div>
<div><h4>Company</h4><a href="/work/">Our Work</a><a href="/process/">Process</a><a href="/services/co-op-condo-renovation/">Co-op &amp; Condo Renovation</a><a href="/faq/">FAQ</a><a href="/blog/">Blog</a><a href="https://www.youtube.com/@onebuildnyc" target="_blank" rel="noopener">YouTube</a><a href="/services/">All Services</a><a href="/contact/">Contact</a></div>
<div><h4>Contact</h4><a href="tel:{PHONE_TEL}">{PHONE_DISPLAY}</a><a href="mailto:{EMAIL}">{EMAIL}</a><p style="margin:10px 0 0">{AREAS}</p></div>
</div>
<div class="legal"><span>© 2026 One Build NYC. One Build NYC is a trade name of ISL Progress Inc. Licensed &amp; insured. NYC Home Improvement Contractor License #621290</span><span>Design-Build · New York City</span></div>
<div class="chakra-strip" aria-hidden="true" style="display:flex;justify-content:center;padding:22px 0 4px;opacity:.35"><img src="/images/chakra-strip.svg" alt="" width="280" height="44" loading="lazy" style="width:280px;max-width:70vw;height:auto"></div>
</div></footer>'''

# <title> overrides for pages whose natural title runs past 60 characters
SEO_TITLES = {
 '/blog/80-percent-carpet-rule-floor-soundproofing/': 'The 80% Carpet Rule & Floor Soundproofing in NYC',
 '/blog/apartment-wood-flooring-nyc/': 'Apartment Wood Flooring in NYC: Solid vs. Engineered',
 '/blog/bathroom-ventilation-installation-nyc/': 'Bathroom Ventilation in NYC: Sizing, Ducting & Code',
 '/blog/con-ed-service-upgrade-nyc/': 'Con Ed Service Upgrades for NYC Brownstones',
 '/blog/condo-renovation-contractor-nyc/': 'Condo Renovation Contractor NYC: How to Hire One',
 '/blog/contractor-payment-schedule-nyc/': 'Contractor Payment Schedules in NYC: What the Law Allows',
 '/blog/hand-painted-murals-chinoiserie/': 'Hand-Painted Chinoiserie & Murals vs Wallpaper',
 '/blog/home-theater-contractor-nyc/': 'Home Theater Contractor in NYC: What to Hire',
 '/blog/home-theater-soundproofing/': 'Home Theater Soundproofing in NYC: What Works',
 '/blog/kitchen-lighting-installation-nyc/': 'Kitchen Lighting Installation in NYC: Planning & Permits',
 '/blog/local-law-152-gas-piping-inspection/': 'Local Law 152 Gas Piping Inspections: NYC Owner Guide',
 '/blog/nyc-bathroom-renovation-cost/': 'NYC Bathroom Renovation Cost in 2026',
 '/blog/nyc-co-op-condo-renovation-alteration-process/': 'NYC Co-op & Condo Alteration Process Explained',
 '/blog/removing-wall-nyc-apartment/': 'Removing a Wall in an NYC Apartment: Permits & Board',
 '/blog/surround-sound-installation-nyc/': 'Surround Sound Installation in NYC: Wiring & Placement',
 '/blog/venetian-plaster-nyc/': 'Venetian Plaster in NYC Apartments: Where It Works',
 '/blog/walk-in-shower-remodel-nyc/': 'Walk-In Shower Remodel in NYC: Cost & Building Rules',
 '/blog/washer-dryer-nyc-apartment/': 'Washer & Dryer in an NYC Apartment: Building Rules',
 '/blog/cost-of-gut-renovation-nyc/': 'Gut Renovation Cost NYC (2026): Per Sq Ft & by Size',
 '/blog/whole-house-renovation-cost-nyc/': 'Whole House Renovation Cost NYC (2026): Price Per Sq Ft',
 '/blog/home-office-renovation-cost-nyc/': 'Home Office Renovation Cost (2026): Price by Room Size',
 '/services/gut-renovations/': 'Gut Renovation NYC: Apartments, Condos & Brownstones',
 '/services/kitchens/': 'Kitchen Remodel NYC | Kitchen Renovation Contractor',
 '/services/bathrooms/': 'Bathroom Remodel NYC | Bathroom Renovation Contractor',
 '/services/renovations/': 'Whole House Renovation NYC, Start to Finish | One Build',
}
def fit_title(t, path):
    if path in SEO_TITLES: return SEO_TITLES[path]
    if len(t) <= 60: return t
    base = t[:-len(" | One Build NYC")] if t.endswith(" | One Build NYC") else t
    if len(base) + 12 <= 60: return base + " | One Build"
    if len(base) <= 60: return base
    LONG_TITLES.append((path, t))
    return t
LONG_TITLES = []
def fit_desc(d):
    d = " ".join(d.split())
    if len(d) <= 155: return d
    sents = re.split(r"(?<=[.!?])\s+", d)
    out = ""
    for x in sents:
        if len((out + " " + x).strip()) <= 155: out = (out + " " + x).strip()
        else: break
    if len(out) >= 90: return out
    cut = d[:154].rsplit(" ", 1)[0].rstrip(",;:")
    return cut + "…"

def page(path, title, desc, body, active="", og=None, extra_ld=None, minimal=False, noindex=False):
    crumb_title = title
    title = fit_title(title, path)
    desc = fit_desc(desc)
    canon = DOMAIN + path
    ogimg = DOMAIN + img(og or "glass-house-kitchen")
    lds = list(extra_ld or [])
    lds.append(breadcrumb_ld(path, crumb_title))
    extra = "".join('<script type="application/ld+json">' + json.dumps(x) + '</script>' for x in lds)
    doc = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
{'<meta name="robots" content="noindex,follow">' if (minimal or noindex) else ""}<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:url" content="{canon}"><meta property="og:image" content="{ogimg}">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#2E2B27">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
{FONTS}
<link rel="stylesheet" href="/assets/site.css?v={CSS_V}">
{ld_json()}{extra}
</head><body>
{"" if minimal else header(active)}
<main id="main">
{body}
</main>
{"" if minimal else footer()}
{"" if minimal else MBAR}
</body></html>'''
    out = os.path.join(ROOT, path.strip("/"), "index.html") if path != "/" else os.path.join(ROOT, "index.html")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    doc = add_img_dims(doc)
    with open(out, "w") as f: f.write(doc)
    if not minimal: PAGES.append(path)

PAGES = []
MBAR = f'<div class="mbar"><a href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a><a class="go" href="/contact/">Book a Walkthrough</a></div>'
import hashlib
CSS_V = hashlib.md5(open(os.path.join(ROOT,'assets','site.css'),'rb').read()).hexdigest()[:8]
import datetime
BUILD_DATE = datetime.date.today().isoformat()

import re
from PIL import Image as _PIL
_DIMS = {}
def _dims(name):
    if name not in _DIMS:
        with _PIL.open(os.path.join(ROOT, "images", name)) as im: _DIMS[name] = im.size
    return _DIMS[name]
def add_img_dims(doc):
    def rep(m):
        tag = m.group(0)
        if " width=" in tag: return tag
        w, h = _dims(m.group(1))
        return tag.replace("<img ", f'<img width="{w}" height="{h}" ', 1)
    return re.sub(r'<img src="/images/([^"]+)"[^>]*>', rep, doc)

SEG_NAMES = {"services":"Services","areas":"Areas","work":"Our Work","process":"Process","faq":"FAQ","contact":"Contact","blog":"Blog"}
def breadcrumb_ld(path, title):
    parts = [p for p in path.strip("/").split("/") if p]
    items = [{"@type":"ListItem","position":1,"name":"Home","item":DOMAIN + "/"}]
    acc = ""
    for i, seg in enumerate(parts):
        acc += "/" + seg
        name = SEG_NAMES.get(seg) or title.split(" | ")[0]
        items.append({"@type":"ListItem","position":i + 2,"name":name,"item":DOMAIN + acc + "/"})
    return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":items}

def local_ld(path, place, place_type="AdministrativeArea", contained=None):
    """HomeAndConstructionBusiness scoped to the place a page is about."""
    area = {"@type": place_type, "name": place}
    if contained: area["containedInPlace"] = {"@type": "AdministrativeArea", "name": contained}
    return {"@context":"https://schema.org","@type":"HomeAndConstructionBusiness","@id":DOMAIN + path + "#business",
            "name":"One Build NYC","url":DOMAIN + path,"telephone":"+1-888-781-7547","email":EMAIL,
            "image":DOMAIN + img("glass-house-kitchen"),"areaServed":area,
            "parentOrganization":{"@type":"Organization","name":"ISL Progress Inc."},
            "description":f"Design-build renovation contractor serving {place}: licensed contractors, plumbers, electricians and automation specialists under one contract."}
BORO_FULL = {"manhattan":"Manhattan, New York, NY","brooklyn":"Brooklyn, New York, NY","queens":"Queens, New York, NY",
             "staten-island":"Staten Island, New York, NY","long-island":"Long Island, NY","westchester":"Westchester County, NY"}

def service_ld(s):
    return {"@context":"https://schema.org","@type":"Service","name":s["name"],"serviceType":s["kicker"],
            "description":s["intro"],"url":f'{DOMAIN}/services/{s["slug"]}/',
            "provider":{"@type":"HomeAndConstructionBusiness","name":"One Build NYC","url":DOMAIN,"telephone":"+1-888-781-7547"},
            "areaServed":["Manhattan","Brooklyn","Queens","Staten Island","Long Island","Westchester"]}

# ---------------------------------------------------------------- pieces
def fig(name, cls="", cap=None, eager=False):
    c = cap if cap is not None else CAP.get(name)
    capm = f'<figcaption>{esc(c)}</figcaption>' if c else ""
    return f'<figure class="{cls}"><img src="{img(name)}" alt="{esc(ALT[name])}" loading="{"eager" if eager else "lazy"}">{capm}</figure>'

def gallery(names, wide=()):
    return '<div class="gallery">' + "".join(fig(n, "w2" if n in wide else "") for n in names) + '</div>'

def pair(title, before, after, lb="Before", la="After"):
    return f'''<div><h3 style="font-family:var(--serif);font-weight:400;font-size:26px;margin-bottom:12px">{esc(title)}</h3>
<div class="pair"><figure><div class="ph"><img src="{img(before)}" alt="{esc(ALT[before])}" loading="lazy"></div><figcaption>{lb}</figcaption></figure>
<figure><div class="ph"><img src="{img(after)}" alt="{esc(ALT[after])}" loading="lazy"></div><figcaption>{la}</figcaption></figure></div></div>'''

def cta(bg="brick-loft-kitchen", heading="One call starts the whole project."):
    return f'''<section class="cta"><img src="{img(bg)}" alt="" loading="lazy">
<div class="wrap"><div class="cta-copy"><div class="eyebrow">Start a Project</div>
<h2 class="h2">{esc(heading)}</h2>
<p class="lead" style="margin:0">Tell us what you're building. We'll bring every trade to the walkthrough.</p>
<div class="btn-row"><a class="btn btn-accent" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a><a class="btn btn-line" href="/contact/">Request a Walkthrough</a></div></div>
<div class="cta-side"><b>One Build NYC</b><span>Licensed contractors, plumbers, electricians and automation specialists</span><span>{AREAS}</span><a href="mailto:{EMAIL}" style="color:var(--accent);font-weight:700">{EMAIL}</a></div>
</div></section>'''

def svc_cards(items=SERVICES):
    out = []
    for s in items:
        out.append(f'''<a class="card" href="/services/{s["slug"]}/"><div class="ph"><img src="{img(s["hero"])}" alt="{esc(ALT[s["hero"]])}" loading="lazy"></div>
<div class="body"><span class="kicker">{esc(s["kicker"])}</span><h3>{esc(s["name"])}</h3><p>{esc(s["short"])}</p><span class="more">View {esc(s["name"].lower())} →</span></div></a>''')
    return '<div class="grid g3">' + "".join(out) + '</div>'

WHY = '''<div class="points">
<div class="point"><b>One walkthrough</b><span>Every trade walks the space together on day one. One scope, one price.</span></div>
<div class="point"><b>Built in the right order</b><span>Plumbing, electrical and low-voltage rough-in happen together, before anything gets closed up.</span></div>
<div class="point"><b>One point of contact</b><span>One project lead, one schedule, one phone number from demo to handoff.</span></div>
<div class="point"><b>Licensed where it counts</b><span>Plumbing and electrical by licensed New York professionals, permitted and inspected.</span></div>
</div>'''

STEPS = '''<ol class="steps">
<li><span class="n">I</span><b>Walkthrough</b><span>Every trade on site with you and your designer.</span></li>
<li><span class="n">II</span><b>One Proposal</b><span>A single scope, schedule and price.</span></li>
<li><span class="n">III</span><b>Demo &amp; Rough-In</b><span>Plumbing, electrical and low-voltage go in together.</span></li>
<li><span class="n">IV</span><b>Close-Up &amp; Finishes</b><span>Drywall, tile, millwork and paint after inspections.</span></li>
<li><span class="n">V</span><b>Commission &amp; Handoff</b><span>Systems tested, programmed and explained to you.</span></li>
</ol>'''

def faq_html(items):
    return '<div class="faq">' + "".join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in items) + '</div>'
def faq_ld(items):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q, a in items]}


NYCS = "https://nycshadesandlights.com"
PARTNER = {
 "smart-home": ("/smart-home.html","smart home systems"),
 "window-treatments": ("/lutron-shades.html","motorized shades"),
 "lighting-control": ("/shading-lighting.html","Lutron lighting control"),
 "home-theater": ("/home-theater.html","home theater systems"),
 "led-walls": ("/led-walls.html","LED video walls"),
}
def partner_block(slug):
    if slug not in PARTNER: return ""
    u, what = PARTNER[slug]
    return f'''<section class="section" style="padding:48px 0;background:#15120f;color:#f2efea"><div class="wrap" style="display:flex;flex-wrap:wrap;gap:24px;align-items:center;justify-content:space-between">
<div style="max-width:720px"><div class="eyebrow" style="color:#d9a56b">Systems partner</div><h2 class="h2" style="color:#fff;margin:10px 0">One Build builds the room. NYC Shades &amp; Lights installs the system.</h2>
<p style="margin:0;opacity:.85">We handle the construction side: framing, blocking, pockets, circuits and pre-wire. Our sister company, NYC Shades &amp; Lights, designs, installs and programs the {what}. They're a Lutron dealer with 19 years in New York.</p></div>
<a class="btn btn-accent" href="{NYCS}{u}" rel="noopener">See {what} at NYC Shades &amp; Lights →</a></div></section>'''

LUTRON = '<div class="lutron-badge"><img src="/assets/lutron-platinum-2026.png" alt="Lutron Platinum Dealer 2026" width="120" height="109" loading="lazy"><div><b>Lutron Platinum Dealer</b><span>Lighting control and motorized shades designed, installed and programmed by a 2026 Lutron Platinum Dealer.</span></div></div>'
# ---------------------------------------------------------------- home
HERO_CATS = ["renovations", "kitchens", "bathrooms", "gut-renovations", "electrical", "plumbing"]

# ---------------------------------------------------------------- YouTube videos
# Newest first. Add each new One Build NYC Short here; tags = service slugs it belongs on.
YOUTUBE = "https://www.youtube.com/@onebuildnyc"
VIDEOS = [
 dict(id="we2Qqm3Y89c", title="Full Gut Renovation Walkthrough | NYC Duplex", date="2026-12-09",
      desc="A duplex gutted top to bottom: new kitchen, wide-plank floors, a custom stair with new railings, built-in closets and two new bathrooms.",
      tags=["gut-renovations", "renovations"]),
 dict(id="UFawSNpcUao", title="Full Apartment Renovation Walkthrough | NYC", date="2026-12-19",
      desc="A full apartment renovation: tile backsplash, wood cabinets, new appliances and floors, an open living space and a new bathroom.",
      tags=["renovations", "kitchens"]),
 dict(id="j_gy5AmOqmQ", title="Bathroom Remodel Mid-Build | Linear Drain + Mosaic Floor", date="2026-12-21",
      desc="A bathroom mid-build: tile up, linear drain, mosaic shower floor, new tub set and tiled, valves roughed in for trim.",
      tags=["bathrooms", "plumbing"]),
 dict(id="kZ4aSAOM2iM", title="Rain Shower Bathroom Remodel | NYC", date="2026-12-13",
      desc="A finished bathroom with pedestal sink, built-in niche, overhead rain shower and handheld.",
      tags=["bathrooms", "plumbing"]),
 dict(id="edbnhFQRNoU", title="Deep Green Kitchen with Island | NYC Kitchen Remodel", date="2026-12-11",
      desc="Deep green cabinets, pro-style range, stainless fridge, an island facing the windows and a built-in wine fridge, before counters.",
      tags=["kitchens"]),
 dict(id="l9-2wb2KV8s", title="Navy Kitchen with LED Toe-Kick Lighting | In Progress", date="2026-12-17",
      desc="Navy cabinets mid-install with LED toe-kick lighting under every cabinet and stainless appliances in.",
      tags=["kitchens", "electrical"]),
 dict(id="oGrP3KMChAw", title="Hardwood Floor Finish Coat | Before the Shine", date="2026-12-23",
      desc="The finish coat on a hardwood floor: thin, even passes wall to wall, then the shine once it dries.",
      tags=["renovations"]),
 dict(id="yLn0tQPlm5E", title="Motorized Shades on a Floor-to-Ceiling Glass Facade", date="2026-12-04",
      desc="Motorized shades across a floor-to-ceiling glass facade, every window lowering in sync for privacy on command.",
      tags=["window-treatments", "smart-home"]),
 dict(id="x0G61kTGUNo", title="Hidden Motorized Shade Pockets | NYC Brick Loft", date="2026-12-04",
      desc="Recessed shade pockets built flush into the ceiling of a historic brick loft, with motorized roller shades that disappear.",
      tags=["window-treatments", "renovations"]),
 dict(id="PDA9bkL20MM", title="Broome Street Loft | Lutron Sivoia QS Shades + RadioRA 2", date="2026-12-01",
      desc="A Broome Street loft with a full kitchen remodel, Lutron Sivoia QS shades, RadioRA 2 lighting control and whole-home audio.",
      tags=["window-treatments", "smart-home", "lighting-control", "kitchens"]),
]
YT_JS = ("<script>document.addEventListener('click',function(e){var a=e.target.closest('.yt');if(!a)return;e.preventDefault();"
         "var f=document.createElement('iframe');f.src='https://www.youtube-nocookie.com/embed/'+a.dataset.id+'?autoplay=1&playsinline=1&rel=0';"
         "f.title=a.dataset.title;f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen';f.allowFullscreen=true;"
         "a.replaceWith(f);});</script>")
def video_card(v):
    return (f'<figure class="vid"><a class="yt" href="https://www.youtube.com/shorts/{v["id"]}" data-id="{v["id"]}" data-title="{esc(v["title"])}" '
            f'aria-label="Play video: {esc(v["title"])}"><img src="https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg" alt="{esc(v["title"])}" loading="lazy" width="480" height="360">'
            f'<span class="play" aria-hidden="true"></span></a><figcaption>{esc(v["title"])}</figcaption></figure>')
def video_grid(vids):
    return '<div class="vid-grid">' + "".join(video_card(v) for v in vids) + '</div>' + YT_JS
def video_ld(vids):
    return [{"@context": "https://schema.org", "@type": "VideoObject", "name": v["title"], "description": v["desc"],
             "thumbnailUrl": f'https://i.ytimg.com/vi/{v["id"]}/hqdefault.jpg', "uploadDate": v["date"],
             "embedUrl": f'https://www.youtube.com/embed/{v["id"]}', "contentUrl": f'https://www.youtube.com/shorts/{v["id"]}'} for v in vids]
def videos_for(slug): return [v for v in VIDEOS if slug in v["tags"]]
def video_section(vids, heading="See it on video.", eyebrow="Project Videos", alt=False):
    if not vids: return ""
    return (f'<section class="section{" alt" if alt else ""}"><div class="wrap"><div class="section-head"><div class="eyebrow">{eyebrow}</div>'
            f'<h2 class="h2">{heading}</h2></div>{video_grid(vids)}'
            f'<div style="margin-top:28px"><a class="btn btn-line" href="{YOUTUBE}" target="_blank" rel="noopener">More on YouTube</a></div></div></section>')
_svc = {s["slug"]: s for s in SERVICES}
cats = "".join(f'<li><a href="/services/{k}/">{_svc[k]["name"]}</a></li>' for k in HERO_CATS)
home = f'''<section class="hero">
<div class="hero-collage" aria-hidden="true">
<img src="{img("blue-kitchen-wall-opening-peninsula")}" alt="" fetchpriority="high"><img src="{img("brownstone-gut-spray-foam-bay-window")}" alt=""><img src="{img("zellige-bath-freestanding-tub")}" alt=""><img src="{img("vaulted-framing")}" alt=""><img src="{img("white-oak-kitchen-quartzite-island")}" alt="">
</div><div class="hero-veil" aria-hidden="true"></div>
<div class="wrap"><div class="hero-inner">
<div class="eyebrow">Design-Build · New York City</div>
<h1>Four licensed trades.<span>One crew. One schedule. One contract. One number to call. No finger-pointing.</span></h1>
<div class="btn-row"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-dark" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
<ul class="cats">{cats}</ul>
<div class="trust"><span><b>✓</b> Licensed Contractors</span><span><b>✓</b> Licensed Plumbers</span><span><b>✓</b> Licensed Electricians</span><span><b>✓</b> Fully Insured</span></div>
</div></div></section>

<section class="section alt"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:18px"><div class="eyebrow">Why One Build</div>
<h2 class="h2">Renovations don't fail in the trades. They fail between them.</h2>
<p class="lead" style="margin:0">The wall gets closed before the speaker wire is in. The plumber waits on the GC, the GC waits on the electrician, and you end up managing all of it. One Build exists so that never lands on you.</p></div>
{WHY}
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Services</div><h2 class="h2">Every trade your project needs. All licensed. One contract.</h2></div>
{svc_cards(CORE_SERVICES)}
<p style="margin-top:28px"><a href="/services/pre-wire-systems/" style="color:var(--accent);font-weight:700">Pre-wire &amp; systems built into your renovation: smart home, shades, lighting control, home theater →</a></p>
</div></section>

<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">Recent Work</div><h2 class="h2">From open walls to finished rooms.</h2></div>
<div class="seq" style="margin-bottom:40px">
<figure><div class="ph"><img src="{img("vaulted-framing")}" alt="{esc(ALT["vaulted-framing"])}" loading="lazy"></div><figcaption><b>01</b> · Framing</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-scaffolding")}" alt="{esc(ALT["vaulted-scaffolding"])}" loading="lazy"></div><figcaption><b>02</b> · Close-up</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-finishes")}" alt="{esc(ALT["vaulted-finishes"])}" loading="lazy"></div><figcaption><b>03</b> · Finishes</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-feature-wall")}" alt="{esc(ALT["vaulted-feature-wall"])}" loading="lazy"></div><figcaption><b>04</b> · Feature wall</figcaption></figure>
</div>
{gallery(["blue-kitchen-wall-opening-peninsula","brownstone-hallway-rough-in","zellige-bath-freestanding-tub","white-oak-kitchen-quartzite-island","onyx-shower-sauna","brownstone-gut-spray-foam-bay-window"], wide=["blue-kitchen-wall-opening-peninsula"])}
<div style="margin-top:32px"><a class="btn btn-accent" href="/work/">See all projects</a></div>
</div></section>

{video_section(VIDEOS, heading="Watch the work.", eyebrow="On Video")}
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Process</div><h2 class="h2">Built in the right order, the first time.</h2></div>
{STEPS}
<div style="margin-top:36px"><a class="btn btn-line" href="/process/">How we work</a></div>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">What people ask before they call.</h2></div>
{faq_html([FAQS[i] for i in HOME_FAQ])}
<p style="margin-top:22px"><a href="/faq/" style="color:var(--accent);font-weight:700">See all questions &amp; answers →</a></p>
</div></section>
{cta()}'''
page("/", "Design-Build Renovation Contractor in NYC | One Build NYC",
     "Design-build renovation in NYC, Long Island and Westchester: licensed contractors, plumbers and electricians under one contract. Call (888) 781-7547.", home, og="blue-kitchen-wall-opening-peninsula", extra_ld=[faq_ld([FAQS[i] for i in HOME_FAQ])])

# ---------------------------------------------------------------- services index
IDX_FAQ = [FAQS[0], FAQS[3], FAQS[8], PLANNING_FAQS[10]]
PROC_FAQ = [FAQS[2], FAQS[6], FAQS[9], PLANNING_FAQS[1], PLANNING_FAQS[3]]
CONTACT_FAQ = [FAQS[12], FAQS[7], FAQS[10], FAQS[11], PLANNING_FAQS[9]]
WORK_FAQ = [PLANNING_FAQS[5], PLANNING_FAQS[4], PLANNING_FAQS[8], FAQS[3]]
idx = f'''<section class="page-hero"><img src="{img("vaulted-feature-wall")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Services</div><div class="eyebrow">Services</div>
<h1>Every trade, one contract.</h1><p>Renovation, plumbing, electrical and technology, planned together and built by one crew.</p></div></section>
<section class="section"><div class="wrap">
<div style="display:flex;flex-direction:column;gap:18px;max-width:860px;margin-bottom:44px">
<h2 class="h2">Why every trade is under one roof.</h2>
<p class="lead" style="margin:0">Most renovations need four kinds of work at once: construction, plumbing, electrical and low voltage. When each comes from a different company, the gaps between them are where schedules slip and walls get opened twice. At One Build NYC those trades are one team working from one scope, so a kitchen comes with its circuits and lighting planned, a bathroom with its plumbing permitted and inspected, and a gut renovation with every wire in the wall before drywall.</p>
<p class="lead" style="margin:0">Start with the service closest to your project. Most jobs end up using several of them, and they are all priced in one proposal.</p></div>
{svc_cards(CORE_SERVICES)}
<div class="article-cta" style="margin-top:36px"><b>Pre-wire &amp; systems</b><span>Smart home, motorized shades, lighting control, home theater and LED walls, framed and wired during construction.</span><div class="btn-row"><a class="btn btn-line" href="/services/pre-wire-systems/">See pre-wire &amp; systems</a></div></div>
<div class="article-cta" style="margin-top:36px"><b>Renovating in a co-op or condo?</b><span>Board packages, alteration agreements, insurance certificates and DOB filings, handled for you.</span><div class="btn-row"><a class="btn btn-accent" href="/services/co-op-condo-renovation/">Co-op &amp; condo renovation</a></div></div>
<div style="margin-top:36px"><div class="eyebrow" style="margin-bottom:12px">Popular projects</div><div class="btn-row">{"".join(f'<a class="btn btn-line btn-sm" href="{L["path"]}">{esc(L["title"])}</a>' for L in LANDINGS)}</div></div>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">Before you choose a service.</h2></div>
{faq_html(IDX_FAQ)}
</div></section>
{cta()}'''
page("/services/", "Renovation Services in NYC | One Build NYC", "Renovations, kitchens, bathrooms, gut renovations, plumbing, electrical, smart home, shades and home theater in NYC, Long Island and Westchester.", idx, extra_ld=[faq_ld(IDX_FAQ)])

SYS_PAGE = f'''<section class="page-hero"><img src="{img("brownstone-hallway-rough-in")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / Pre-Wire &amp; Systems</div><div class="eyebrow">Pre-Wire &amp; Systems</div>
<h1>Pre-wire and systems, built in during construction.</h1><p>The framing, backing, conduit and wiring for smart home, shades, lighting control and theaters, done while the walls are open.</p></div></section>
<section class="section"><div class="wrap">
<div style="display:flex;flex-direction:column;gap:18px;max-width:860px;margin-bottom:44px">
<h2 class="h2">Get the wiring in before the drywall goes up.</h2>
<p class="lead" style="margin:0">The cheapest time to run a shade wire, a keypad box or a speaker line is when the studs are still open. On our renovations, the construction crew frames shade pockets, adds blocking for TVs and screens, and pulls the low-voltage wiring on the same schedule as plumbing and electrical rough-in. Nothing gets opened up twice.</p>
<p class="lead" style="margin:0">The equipment, programming and system work is handled by our partner, NYC Shades &amp; Lights. One Build builds the room; they install and set up the system.</p></div>
{svc_cards(SYSTEM_SERVICES)}
</div></section>
{cta()}'''
page("/services/pre-wire-systems/", "Smart Home & Shade Pre-Wire in NYC | One Build NYC", "Shade pockets, keypad boxes, speaker and network wiring framed and pulled during your NYC renovation, before drywall. Call (888) 781-7547.", SYS_PAGE)

def _bname(slug): return next(x["name"] for x in AREAS_LIST if x["slug"] == slug)
def boro_section(svc):
    lab = BORO_SVC_LABEL[svc]
    cards = "".join(f'<div class="point"><h3 style="font-size:19px;margin:0">{lab} in {esc(_bname(b))}</h3><span>{esc(t)}</span><a href="/areas/{b}/" style="color:var(--accent);font-weight:700;font-size:15px">Renovating in {esc(_bname(b))} →</a></div>' for b, t in BORO_SVC[svc].items())
    reads = " · ".join(f'<a href="{u}" style="color:var(--accent);font-weight:700">{esc(n)}</a>' for n, u in BORO_SVC_READ[svc])
    return f'''<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">By borough</div><h2 class="h2">{lab} in Manhattan, Brooklyn, Queens and Staten Island.</h2></div>
<div class="points">{cards}</div>
<p style="margin-top:28px">Planning guides: {reads}</p>
</div></section>'''
def area_svc_section(b):
    if b not in BORO_SVC["kitchens"]: return ""
    bn = esc(_bname(b))
    cards = "".join(f'<div class="point"><h3 style="font-size:19px;margin:0">{BORO_SVC_LABEL[k]} in {bn}</h3><span>{esc(BORO_SVC[k][b])}</span><a href="/services/{k}/" style="color:var(--accent);font-weight:700;font-size:15px">{BORO_SVC_LABEL[k]} →</a></div>' for k in ("kitchens","bathrooms"))
    return f'''<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Kitchens &amp; bathrooms</div><h2 class="h2">Kitchen and bathroom remodeling in {bn}.</h2></div>
<div class="points" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{cards}</div>
{area_landing_links(b)}
</div></section>'''

def svc_desc(s):
    for tail in (" Licensed trades, one contract. Call (888) 781-7547.", " One contract. Call (888) 781-7547.", " Call (888) 781-7547.", ""):
        d = s["short"] + tail
        if len(d) <= 155: return d
    return s["short"]

def svc_detail_section(s):
    det = SVC_DETAIL.get(s["slug"])
    paras = "".join(f'<p class="lead" style="margin:0">{esc(x)}</p>' for x in det[1]) if det else ""
    head = f'<div style="display:flex;flex-direction:column;gap:18px;max-width:860px;margin-bottom:44px"><h2 class="h2">{esc(det[0])}</h2>{paras}</div>' if det else ""
    links = area_landing_links(None, s["slug"])
    return f'''<section class="section alt"><div class="wrap">
{head}<div class="section-head"><div class="eyebrow">How it runs</div><h2 class="h2">{esc(s["name"])}, start to finish.</h2></div>
{STEPS}
{links}
</div></section>'''

def area_landing_links(b, svc=None):
    """Links to the borough/service landing pages that apply to borough b (or service svc)."""
    bn = {x["slug"]: x["name"] for x in AREAS_LIST}.get(b)
    hits = [L for L in LANDINGS if (b and bn in L["area"] and len(L["area"]) == 1) or (svc and L["svc"] == svc)]
    if not hits: return ""
    links = "".join(f'<a class="btn btn-line btn-sm" href="{L["path"]}">{esc(L["title"])}</a>' for L in hits)
    return f'<div style="margin-top:28px"><div class="eyebrow" style="margin-bottom:12px">Popular projects</div><div class="btn-row">{links}</div></div>'

SVC_DETAIL = {
 "renovations": ("How a renovation runs with one crew.", [
  "Every renovation starts with one walkthrough where the carpenter, plumber, electrician and low-voltage lead look at the space with you. From that visit you get one written proposal with the scope broken out by trade and a schedule that shows when each trade is on site.",
  "Demolition is followed by rough-in for every trade at once, so plumbing, electrical and wiring for lighting, shades, audio and network are in the walls before inspections. Only after inspections do drywall, flooring, tile, millwork and paint go in. One project lead runs that sequence and is the person you call from start to finish, whether the job is one room, a full floor or an addition with a deck and patio outside."]),
 "plumbing": ("Plumbing that keeps pace with the rest of the job.", [
  "On most renovations the plumber is a subcontractor who shows up when the schedule allows, and tile or drywall waits. Our licensed New York plumbers work on the same schedule as the construction crew, so supply, drain, vent and gas rough-in is finished and inspected before anything is closed up.",
  "In older buildings, opening a wall often turns up galvanized supply lines or cast-iron drains near the end of their life. When that happens we show you what we found and price the fix before it's done. Permits and Department of Buildings filings are made by our licensed plumbers under their own licenses, and in co-ops and condos we coordinate riser shutdowns and work hours with the building."]),
 "electrical": ("Power and control designed as one system.", [
  "Electrical work on a renovation is more than outlets. A new kitchen needs dedicated appliance circuits, a bathroom needs GFCI protection and a properly vented fan, and lighting control, motorized shades and AV all need power in the right place before the walls close. Our licensed New York electricians plan those circuits with the layout instead of reacting to it.",
  "Older apartments and houses often need a panel upgrade to carry modern loads, especially when gas cooking is replaced with induction or an EV charger is added. We check the capacity, file the permits with the Department of Buildings, and coordinate with the building or the utility when the service itself has to change."]),
 "commercial": ("Built to open on a date.", [
  "A commercial space has a lease clock running and an opening date that doesn't move. We build out the interior, run the electrical and plumbing, and install the systems the business depends on in the same sequence, so the network, cameras, displays and audio are tested before the doors open rather than after.",
  "Because our sister company handles the low-voltage side on the same schedule, structured cabling, Wi-Fi, conference rooms, background music, digital signage and LED walls are planned with the build-out instead of added by a separate vendor later. Retail stores, offices, restaurants, dispensaries and houses of worship each get one contract, one schedule and one point of contact, with everything handed over documented."]),
}

LK = 'style="color:var(--accent);font-weight:700"'
def extra_section(eyebrow, heading, blocks, alt=False):
    """Long-form copy blocks. Text is trusted HTML (may contain links)."""
    inner = "".join(f'<div class="point"><h3 style="font-size:19px;margin:0">{h}</h3><span>{t}</span></div>' for h, t in blocks)
    return f'''<section class="section{" alt" if alt else ""}"><div class="wrap">
<div class="section-head"><div class="eyebrow">{eyebrow}</div><h2 class="h2">{heading}</h2></div>
<div class="points" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{inner}</div>
</div></section>'''

SVC_EXTRA = {
 "kitchens": ("Planning a kitchen", "What decides a kitchen renovation in NYC.", [
  ("Where the sink and range sit", 'Keeping them in place is the biggest saving. Moving them means new drain, water or gas lines, permits and, in a co-op or condo, the board\'s approval of the new layout.'),
  ("Electrical capacity", f'Induction, a wall oven and a dishwasher each want their own circuit, and many older apartments run short. We check the panel first. See <a href="/blog/electrical-panel-upgrade-nyc/" {LK}>panel upgrades</a>.'),
  ("Opening the wall", f'Joining the kitchen to the living room is the most asked-for change. Whether the wall can go depends on what\'s in it and what it holds up. Read <a href="/blog/open-concept-kitchen-remodel-nyc/" {LK}>open-concept kitchens</a>.'),
  ("Cabinet lead times", 'Cabinets and countertops usually set the schedule, not the labor. We order once the layout is approved and start demolition when delivery dates are real, so you aren\'t living without a kitchen while you wait.'),
  ("What it costs", f'Brick Underground puts a mid-range NYC kitchen at about $25,000 to $40,000, and $90,000 and up for larger kitchens with high-end finishes. Those are published figures, not a quote. See the full <a href="/blog/nyc-kitchen-renovation-cost/" {LK}>NYC kitchen cost guide</a>.'),
  ("Kitchens by borough", f'Building type changes the job. See kitchens in <a href="/services/kitchens/manhattan/" {LK}>Manhattan</a> and <a href="/services/kitchens/brooklyn/" {LK}>Brooklyn</a>.'),
 ]),
 "gut-renovations": ("By building type", "What a gut renovation involves in your kind of home.", [
  ("Condo gut renovation", f'You own the interior, but the building controls who works there, when, and with what insurance. We prepare the alteration package and certificates, then handle DOB filings, demolition and rough-in. Full details are in our <a href="/blog/condo-gut-renovation-nyc/" {LK}>condo gut renovation guide</a>.'),
  ("Co-op gut renovation", f'The board reviews the plans before work starts and often restricts moving a kitchen or bathroom over a neighbor\'s living space. We check the alteration agreement and the risers before the layout is drawn. See how the <a href="/blog/nyc-co-op-condo-renovation-alteration-process/" {LK}>alteration process</a> works.'),
  ("Brownstone and townhouse gut renovation", f'More floors, more mechanical systems, and often structural, roof or facade work. Exterior changes in a historic district go through Landmarks review. Read about <a href="/services/brownstone-renovation/" {LK}>brownstone renovation</a>.'),
  ("Lofts and houses", f'Open plans and older houses usually need new electrical capacity and new plumbing runs before finishes. For houses and co-ops in Queens, see <a href="/blog/gut-renovation-queens/" {LK}>gut renovation in Queens</a>.'),
  ("What a gut renovation costs", f'Brick Underground\'s published NYC averages put a gut with mid-range materials at $250 to $300 per square foot, before design, permits and building fees. Our <a href="/blog/cost-of-gut-renovation-nyc/" {LK}>gut renovation cost guide</a> shows how to turn that into a budget. Your own price comes from a walkthrough and a written scope.'),
  ("How long it takes", 'Brick Underground puts an apartment renovation at 4 to 6 months of construction and about 12 months start to finish, because design, board approval and permits take a large part of the year. Brownstones run longer. You get a written schedule with the proposal.'),
 ]),
 "renovations": ("Whole house renovation", "Renovating a whole house or apartment in NYC.", [
  ("Decide the scope first", 'A cosmetic refresh, a mid-range renovation and a full gut are three different jobs with different permits, schedules and prices. We walk the home, look at the wiring, pipe and panel, and tell you which one you actually need.'),
  ("One budget for every trade", f'Rooms are only half of a whole-house budget. The other half is the systems behind them. Our <a href="/blog/whole-house-renovation-cost-nyc/" {LK}>whole house renovation cost guide</a> breaks it down by home size, by room and by system.'),
  ("Living there or moving out", f'Some jobs can be phased floor by floor, others can\'t. Water, kitchen and dust decide it. Read <a href="/blog/living-through-renovation-nyc/" {LK}>living through a renovation</a> before you plan the move.'),
  ("When it becomes a gut", f'If the wiring, plumbing and walls all need replacing, a full <a href="/services/gut-renovations/" {LK}>gut renovation</a> is often the cleaner route, since every system goes in once, in order, before the walls close.'),
  ("What a whole house renovation costs", f'Brick Underground\'s published NYC averages run $100 to $200 per square foot for a basic renovation and $250 to $300 for a gut with mid-range materials, before design, permits and building fees. That puts a 1,100 sq ft two-bedroom at about $110,000 to $220,000, or $275,000 to $330,000 as a gut. Your own price comes from a walkthrough and a written scope.'),
  ("How long it takes", 'Brick Underground puts a co-op or condo at 4 to 6 months of construction and about 12 months start to finish, and a brownstone at 6 to 8 months of construction and 12 months or more overall. Roughly half of that year is design, board approval and permits, so those start first.'),
  ("Co-op and condo approvals", f'The building\'s alteration agreement sets the work hours, insurance and what can move. We read it before the layout is drawn, prepare the package for your managing agent and book the freight elevator. See <a href="/services/co-op-condo-renovation/" {LK}>co-op and condo renovation</a>.'),
  ("Brownstones, townhouses and houses", f'More floors and more systems: boiler, roof, facade and structure can all be part of the job, and exterior changes in a historic district need Landmarks approval. See <a href="/services/brownstone-renovation/" {LK}>brownstone renovation</a>.'),
 ]),
}
AREA_EXTRA = {
 "brooklyn": ("Home renovation in Brooklyn", "How we renovate Brooklyn homes, by type.", [
  ("Brownstones and townhouses", f'Parlor floors opened up, baths added, plumbing and electrical replaced floor by floor, original trim and mantels protected. In a historic district, exterior changes need Landmarks approval, so that goes on the schedule first. See <a href="/services/brownstone-renovation/" {LK}>brownstone renovation</a>.'),
  ("Rowhouses and two-family houses", 'Kitchens joined to dining rooms, basements finished, bathrooms rebuilt and old panels replaced. If you live on one floor and rent another, we plan water and power shutdowns around both.'),
  ("Lofts", 'Exposed brick, high ceilings and long runs. We plan where wiring, ducts and lighting go before anything is framed, so what you like about the loft stays visible.'),
  ("Co-op and condo apartments", f'The building\'s alteration agreement sets work hours, insurance and what can move. We prepare the package for your managing agent. More on <a href="/services/co-op-condo-renovation/" {LK}>co-op and condo renovation</a>.'),
  ("Whole house renovation", f'Every room and every system on one contract. Start with our <a href="/blog/whole-house-renovation-cost-nyc/" {LK}>whole house renovation cost guide</a> to see how size and scope move the budget.'),
  ("Kitchens and bathrooms", f'The two rooms most Brooklyn renovations start with. See <a href="/services/kitchens/brooklyn/" {LK}>kitchen remodeling in Brooklyn</a> and <a href="/services/bathrooms/brooklyn/" {LK}>bathroom remodeling in Brooklyn</a>.'),
 ]),
}
AREA_FAQ_EXTRA = {
 "brooklyn": [
  ("How much does a home renovation cost in Brooklyn?", "It depends on scope. Brick Underground's published NYC averages run from $100 to $200 per square foot for basic work to $250 to $300 for a gut with mid-range materials, before design, permits and building fees. We price your home after a walkthrough, with the scope broken out by trade."),
  ("Do I need a permit to renovate a house in Brooklyn?", "Painting, flooring and cabinet swaps usually don't need one. Moving walls, plumbing, gas or electrical usually does. Our licensed plumbers and electricians file their own permits, and we tell you in writing which ones your job needs before you sign."),
  ("Do you renovate brownstones in Brooklyn historic districts?", "Yes. Interior work follows the usual Department of Buildings process. Exterior changes such as windows, doors, stoops and facades also need Landmarks Preservation Commission approval, so we build that time into the schedule."),
 ],
}

# ---------------------------------------------------------------- service pages
for s in SERVICES:
    others = [o for o in SERVICES if o["slug"] != s["slug"]][:3] if s["slug"] in ("renovations",) else [o for o in SERVICES if o["slug"] != s["slug"]]
    # pick 3 related services
    order = [o["slug"] for o in SERVICES]
    i = order.index(s["slug"])
    related = [SERVICES[(i + k) % len(SERVICES)] for k in (1, 2, 3)]
    inc = "".join(f"<li>{esc(x)}</li>" for x in s["includes"])
    body = f'''<section class="page-hero"><img src="{img(s["hero"])}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / {esc(s["name"])}</div>
<div class="eyebrow">{esc(s["kicker"])}</div><h1>{esc(s["title"])}</h1><p>{esc(s["short"])}</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.6)" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section>

<section class="section"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:18px"><div class="eyebrow">{esc(s["name"])}</div>
<h2 class="h2">One crew. One schedule.</h2><p class="lead" style="margin:0">{esc(s["intro"])}</p></div>
<div><h3 style="font-size:13px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:18px">What's included</h3><ul class="checklist">{inc}</ul>{LUTRON if s["slug"] in ("smart-home","lighting-control","window-treatments") else ""}</div>
</div></section>

{partner_block(s["slug"])}
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">Our Work</div><h2 class="h2">{esc(s["name"])} projects</h2></div>
{gallery(s["gallery"], wide=[s["gallery"][0]])}
</div></section>
{video_section(videos_for(s["slug"]), heading=f'{esc(s["name"])} on video.')}

<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Why One Build</div><h2 class="h2">Every trade on the same schedule.</h2></div>
{WHY}
</div></section>

{boro_section(s["slug"]) if s["slug"] in BORO_SVC else ""}
{extra_section(*SVC_EXTRA[s["slug"]]) if s["slug"] in SVC_EXTRA else ""}
{svc_detail_section(s)}
<section class="section" style="padding:56px 0"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">{esc(s["name"])} across New York</div><div class="btn-row">{"".join(f'<a class="btn btn-line btn-sm" href="/areas/{a["slug"]}/">{a["name"]}</a>' for a in AREAS_LIST)}</div></div></section>

<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">{esc(s["name"])} questions.</h2></div>
{faq_html(SVC_FAQS[s["slug"]])}
<p style="margin-top:22px"><a href="/faq/" style="color:var(--accent);font-weight:700">See all questions &amp; answers →</a></p>
</div></section>

<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Related Services</div><h2 class="h2">Usually part of the same project.</h2></div>
{svc_cards(related)}
</div></section>
{cta(bg=s["hero"])}'''
    page(f'/services/{s["slug"]}/', f'{s["title"]} | One Build NYC',
         svc_desc(s), body, og=s["hero"], extra_ld=[service_ld(s), faq_ld(SVC_FAQS[s["slug"]])] + video_ld(videos_for(s["slug"])))

# ---------------------------------------------------------------- work
baths = SVC["bathrooms"]["gallery"]
work = f'''<section class="page-hero"><img src="{img("blue-kitchen-wall-opening-peninsula")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Our Work</div><div class="eyebrow">Our Work</div>
<h1>From open walls to finished rooms.</h1><p>Real projects, photographed on site, from rough-in to handoff.</p></div></section>
<section class="section"><div class="wrap" style="max-width:900px;display:flex;flex-direction:column;gap:18px">
<p class="lead" style="margin:0">Every photo on this page is from a One Build NYC job: co-op and condo apartments, brownstones, lofts and houses across Manhattan, Brooklyn, Queens, Staten Island, Long Island and Westchester. We show the rough-in as well as the finished rooms, because the part of a renovation you can't see after the walls close is the part that decides whether it lasts.</p>
<p class="lead" style="margin:0">Look for the pipes, circuits, back boxes and low-voltage runs in the "before the walls close" photos. That's the work our licensed plumbers, electricians and automation team do together, on one schedule, before drywall and tile go in.</p>
</div></section>
{video_section(VIDEOS, heading="Projects on video.")}

<section class="section"><div class="wrap">
<div class="block"><div class="block-head"><h3>Vaulted great room, studs to finish</h3><span>One crew · four stages</span></div>
<div class="seq">
<figure><div class="ph"><img src="{img("vaulted-framing")}" alt="{esc(ALT["vaulted-framing"])}" loading="lazy"></div><figcaption><b>01</b> · Framing</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-scaffolding")}" alt="{esc(ALT["vaulted-scaffolding"])}" loading="lazy"></div><figcaption><b>02</b> · Close-up</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-finishes")}" alt="{esc(ALT["vaulted-finishes"])}" loading="lazy"></div><figcaption><b>03</b> · Finishes</figcaption></figure>
<figure><div class="ph"><img src="{img("vaulted-feature-wall")}" alt="{esc(ALT["vaulted-feature-wall"])}" loading="lazy"></div><figcaption><b>04</b> · Feature wall</figcaption></figure>
</div></div>

<div class="block"><div class="block-head"><h3>Before the walls close</h3><span>Rough-in · pre-wire · back boxes</span></div>
{gallery(["brownstone-gut-spray-foam-bay-window","brownstone-hallway-rough-in","kitchen-rough-in-blocking","brownstone-rough-in","hydronic-manifold-pumps","wall-hung-navien-units","high-rise-prewire-protected","basement-theater-framing","tv-niche-drywall-prewire","led-wall-cabinets-back","theater-speaker-backboxes","steel-stud-rough-in","speaker-backbox-framing","theater-wall-prep","drywall-low-voltage"], wide=["brownstone-rough-in"])}</div>

<div class="block grid g2" style="gap:44px 28px">
{pair("Dining room mural wall","dining-mural-before","dining-mural-after")}
{pair("Kids' bedroom","kids-room-before","kids-room-striped-after")}
{pair("Brick loft kitchen","brick-loft-before","brick-loft-kitchen")}
{pair("Brownstone fireplace wall","fireplace-tv-before","fireplace-tv-after")}
{pair("Living room media wall","media-wall-before","media-wall-after")}
{pair("Country house addition","addition-exterior","addition-interior","Shell","Interior")}
{pair("Decks & pavers","composite-deck","deck-paver-patio","Composite deck","Deck with paver patio")}
{pair("High-rise drop-down screen","drop-screen-install","drop-screen-river-view","Install","Finished")}
{pair("Back office slat wall","slat-wall-install","slat-wall-camera-monitor","Install","Finished")}
{pair("Bay window shades","bay-window-shades-before","bay-window-shades-after","Install day","Finished")}
</div>

<div class="block"><div class="block-head"><h3>Kitchens, built-ins &amp; millwork</h3><span>Cabinetry · stone · finish carpentry</span></div>
{gallery(["oak-kitchen-waterfall-island","oak-wet-bar-wine-fridge","condo-kitchen-peninsula-stools","condo-kitchen-open-living","fluted-pilaster-install"], wide=["oak-kitchen-waterfall-island"])}</div>

<div class="block"><div class="block-head"><h3>Manhattan loft, finished end to end</h3><span>Millwork · recessed shades · lighting · bath</span></div>
{gallery(["terrace-solar-shades-manhattan","drop-down-projection-screen-living-room","brooklyn-bedroom-shades-raised","loft-shade-pockets-cut","loft-oak-bookcase-shades","loft-shades-three-windows","loft-shades-built-ins-wide","loft-shades-wide-floor","loft-recessed-shade-pocket","loft-shade-side-channel","shade-hembar-brush-seal","loft-sheer-arched-windows","platform-room-pendants","walk-in-closet-led","oak-wardrobe-tile-wall","oak-panel-wall-cabinet","terrace-slider-shade","zellige-bath-freestanding-tub","zellige-double-vanity"])}</div>

<div class="block grid g2" style="gap:44px 28px">
{pair("Waterfront bedroom shades","waterfront-bedroom-shades-half","waterfront-bedroom-blackout","Daytime","Blackout")}
{pair("Loft shades, day and night","loft-shades-half-down","loft-blackout-evening","Daytime","Evening")}
{pair("Stair step lights","stair-step-lights-install","stair-step-lights-finished","Install","Finished")}
{pair("Recessed shade pocket","shade-pocket-ceiling-open","shade-pocket-motor-lead","Ceiling open","Closed in")}
</div>

<div class="block"><div class="block-head"><h3>Bathrooms</h3><span>Tile · plumbing · lighting · fixtures</span></div>
{gallery(baths, wide=["double-vanity-marble-shower","black-white-smart-bath"])}</div>

<div class="block"><div class="block-head"><h3>Theaters, lounges &amp; media</h3><span>Low voltage · lighting · AV</span></div>
{gallery(["led-wall-lounge","mirror-tv-linear-fireplace","tv-niche-soundbar-flush","projector-ceiling-speakers","living-room-tv-cellular-shades","drop-screen-river-view","projector-media-room","led-theater-lounge","private-theater","led-accent-theater","theater-seats-screen","theater-riser-seating","audio-listening-room","glass-cantilever-stair","lounge-bar","walnut-media-wall","dining-room"], wide=["led-wall-lounge"])}</div>

<div class="block"><div class="block-head"><h3>Commercial &amp; conference rooms</h3><span>AV · network · cameras</span></div>
{gallery(["boardroom-av","digital-pricing-displays","display-wall-install","conference-displays","conference-projection","corner-cameras-conduit","camera-conduit-brick","cable-headend-rack"], wide=["boardroom-av"])}</div>

<div class="block" style="margin-bottom:0"><div class="block-head"><h3>Homes &amp; outdoor</h3><span>Renovation · lighting · exterior</span></div>
{gallery(["penthouse-river-view-shades","glass-house-kitchen","blue-shaker-kitchen-waterfall-peninsula","white-slab-kitchen-peninsula","dining-room-shades-track-lighting","sky-ceiling-led-bathroom","slat-wall-fireplace-speakers","gray-shaker-kitchen","lighting-keypad-gang","lutron-scene-keypad","video-intercom-door","brick-stair-step-lights","lit-oak-shelving","fireplace-tv-vaulted","white-shaker-kitchen","white-shaker-pantry-wall","loft-ceiling-speakers","beamed-kitchen","condo-shades-track-lighting","high-rise-bedroom-tv","edison-chandelier-shades","primary-suite-shades","gallery-lighting","paver-patio","patio-lighting-rendering"], wide=["glass-house-kitchen","patio-lighting-rendering"])}</div>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">About our work.</h2></div>
{faq_html(WORK_FAQ)}
</div></section>
{cta()}'''
page("/work/", "Renovation Projects: Before & After | One Build NYC",
     "Before and after renovation, kitchen, bathroom, home theater and outdoor projects by One Build NYC in New York City, Long Island and Westchester.", work, active="work", og="blue-kitchen-wall-opening-peninsula", extra_ld=video_ld(VIDEOS) + [faq_ld(WORK_FAQ)])

# ---------------------------------------------------------------- process
proc = f'''<section class="page-hero"><img src="{img("ceiling-rough-in")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Process</div><div class="eyebrow">Process</div>
<h1>Built in the right order, the first time.</h1><p>Every trade on the same schedule, so nothing gets ripped back open later.</p></div></section>
<section class="section"><div class="wrap">{STEPS}</div></section>
<section class="section"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Stage by stage</div><h2 class="h2">What happens at each step.</h2></div>
<div class="article">
<h3>1. Walkthrough</h3><p>We meet you at the space with every trade that will touch the job: construction, plumbing, electrical and low voltage. Bring your designer or architect if you have one. We look at the walls, the panel, the plumbing and, in an apartment, the alteration agreement and the risers, and talk through what you want the finished space to do.</p>
<h3>2. One proposal</h3><p>You get one written proposal with the scope broken out by trade and a schedule. Finishes and fixtures are picked early, so lead times and costs are known before demolition, and anything left open is listed clearly. In co-ops and condos, this is also when we prepare the board package and certificates of insurance.</p>
<h3>3. Demo and rough-in</h3><p>After demolition, plumbing, electrical and low-voltage rough-in happen together: supply and drain lines, circuits and the panel, and the wiring for lighting control, shades, audio, network and cameras. If opening the walls turns up old piping, bad wiring or damage, we stop, show you, and price the fix in writing before going on.</p>
<h3>4. Inspections, close-up and finishes</h3><p>Permits are filed by our licensed plumbers and electricians, and inspections happen with everything visible. Only then do insulation, drywall, tile, millwork, flooring and paint go in. Because rough-in was coordinated, nothing has to be opened back up.</p>
<h3>5. Commissioning and handoff</h3><p>Fixtures and devices are installed, lighting scenes, shades and audio are programmed and tested, and we walk you through how everything works. In buildings, we handle the final inspections and close-out paperwork the board needs to return your deposit.</p>
</div></div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">On the Job</div><h2 class="h2">What each stage looks like.</h2></div>
<div class="gallery">
{fig("brownstone-rough-in", cap="Rough-in on brick")}{fig("shade-selections", cap="Selections")}{fig("framing-rough-in", cap="Framing & plumbing")}{fig("ceiling-rough-in", cap="Rough-in")}
{fig("projector-install", cap="Install day")}{fig("equipment-rack", cap="Low-voltage head end")}{fig("protected-job-site", cap="Protected job site")}{fig("electrical-panel-drivers", cap="Panel & drivers")}{fig("shade-power-panels", cap="Commissioned")}
</div></div></section>
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Why One Build</div><h2 class="h2">One contract. One number to call.</h2></div>{WHY}</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">Process questions.</h2></div>
{faq_html(PROC_FAQ)}
</div></section>
{cta()}'''
page("/process/", "How a Renovation Runs: Our Process | One Build NYC", "How One Build NYC runs a renovation: one walkthrough, one proposal, coordinated rough-in, inspections, finishes and commissioning.", proc, active="process", og="ceiling-rough-in", extra_ld=[faq_ld(PROC_FAQ)])

# ---------------------------------------------------------------- contact
checks = "".join(f'<label><input type="checkbox" name="services" value="{s["name"]}"> {s["name"]}</label>' for s in SERVICES)
contact = f'''<section class="page-hero" style="min-height:380px"><img src="{img("brick-loft-kitchen")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Contact</div><div class="eyebrow">Contact</div>
<h1>Book a walkthrough.</h1><p>Tell us about the project. We'll bring every trade to the walkthrough.</p></div></section>
<section class="section"><div class="wrap split" style="align-items:flex-start">
<div style="display:flex;flex-direction:column;gap:22px;flex:0 1 380px">
<div><div class="eyebrow" style="margin-bottom:10px">Call</div><a href="tel:{PHONE_TEL}" style="font-family:var(--serif);font-size:34px">{PHONE_DISPLAY}</a></div>
<div><div class="eyebrow" style="margin-bottom:10px">Email</div><a href="mailto:{EMAIL}" style="font-size:20px;font-weight:600">{EMAIL}</a></div>
<div><div class="eyebrow" style="margin-bottom:10px">Service Area</div><p style="margin:0;color:var(--ink2)">{AREAS}</p></div>
</div>
<form class="form" name="walkthrough" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="company_url">
<input type="hidden" name="form-name" value="walkthrough">
<p class="hidden"><label>Leave blank <input name="company_url"></label></p>
<label>Name<input name="name" autocomplete="name" required></label>
<label>Phone<input name="phone" type="tel" autocomplete="tel" required></label>
<label>Email<input name="email" type="email" autocomplete="email"></label>
<label>Project location<input name="location" placeholder="Neighborhood or town"></label>
<fieldset class="full"><legend>What do you need?</legend><div class="checks">{checks}</div></fieldset>
<label class="full">How did you hear about us?<select name="source"><option value="">Choose one</option><option>Google search</option><option>Google Maps</option><option>ChatGPT or another AI assistant</option><option>Houzz</option><option>Instagram</option><option>Referral from a friend or client</option><option>Architect or designer</option><option>Building or managing agent</option><option>Other</option></select></label>
<label class="full">Tell us about the project<textarea name="message"></textarea></label>
<div class="full"><button class="btn btn-accent" type="submit" style="border:0;cursor:pointer;font-family:inherit">Request a Walkthrough</button></div>
</form>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">What happens next</div><h2 class="h2">After you reach out.</h2></div>
<ol class="steps">
<li><span class="n">I</span><b>We call you back</b><span>A short call about the space, the building and what you want to build.</span></li>
<li><span class="n">II</span><b>Walkthrough</b><span>Every trade visits the space with you and your designer.</span></li>
<li><span class="n">III</span><b>Proposal</b><span>One written scope, schedule and price, broken out by trade.</span></li>
</ol>
<div class="article" style="margin-top:36px">
<h3>Helpful to have ready</h3>
<ul class="checklist" style="grid-template-columns:1fr;margin:8px 0 22px"><li>Photos of the space and anything you like the look of</li><li>Your building's alteration agreement, if you're in a co-op or condo</li><li>Drawings or a design from your architect or designer, if you have them</li><li>A rough sense of timing, such as a move-in date or a lease deadline</li></ul>
<p>You don't need a finished design to call. A rough idea of the project is enough to start the conversation.</p>
<h3>Where we work</h3>
<p>We take on renovations across Manhattan, Brooklyn, Queens and Staten Island, plus Long Island and Westchester, for apartments, brownstones, houses and commercial spaces. Our renovation crew is based on Staten Island, and walkthroughs are scheduled around your building's access rules and your calendar.</p>
</div>
<div class="section-head" style="margin-top:48px"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">Before you book.</h2></div>
{faq_html(CONTACT_FAQ)}
</div></section>'''
contact += '''<script>try{var q=new URLSearchParams(location.search).get("src");if(q==="instagram"){var s=document.querySelector('select[name="source"]');if(s)s.value="Instagram";}}catch(e){}</script>'''
page("/contact/", "Contact | Book a Walkthrough | One Build NYC", "Book a walkthrough with One Build NYC: every trade at one visit, then one written proposal. Call (888) 781-7547 or email info@onebuildnyc.com.", contact, active="contact", extra_ld=[faq_ld(CONTACT_FAQ)])


# ---------------------------------------------------------------- FAQ + areas
def hood_links(borough):
    hs = [h for h in HOODS if h["borough"] == borough]
    if not hs: return ""
    bn = next(x["name"] for x in AREAS_LIST if x["slug"] == borough)
    links = "".join(f'<a class="btn btn-line btn-sm" href="/areas/{borough}/{h["slug"]}/">{esc(h["name"])}</a>' for h in hs)
    return f'<section class="section" style="padding:56px 0 0"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">{esc(bn)} neighborhoods</div><div class="btn-row">{links}</div></div></section>'


faq_body = f"""<section class="page-hero" style="min-height:380px"><img src="{img("ceiling-rough-in")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / FAQ</div><div class="eyebrow">FAQ</div>
<h1>Questions &amp; answers.</h1><p>Permits, timelines, buildings, pricing, and how each trade works under one contract.</p></div></section>
<section class="section"><div class="wrap" style="max-width:900px">
<nav class="faq-jump"><a href="#general">General</a><a href="#planning">Budget, hiring &amp; planning</a>{"".join(f'<a href="#{x["slug"]}">{x["name"]}</a>' for x in SERVICES)}</nav>
<h2 class="faq-group" id="general">General</h2>{faq_html(FAQS)}
<h2 class="faq-group" id="planning">Budget, hiring &amp; planning</h2>{faq_html(PLANNING_FAQS)}
{"".join(f'<h2 class="faq-group" id="{x["slug"]}">{esc(x["name"])} <a href="/services/{x["slug"]}/">View service →</a></h2>' + faq_html(SVC_FAQS[x["slug"]]) for x in SERVICES)}
</div></section>
{cta()}"""
page("/faq/", "Renovation FAQ: Permits, Timelines & Costs in NYC | One Build NYC",
     "Answers about NYC renovation permits, co-op alterations, bathroom and gut renovation timelines, pricing, and adding smart home or theater during a remodel.",
     faq_body, active="faq", og="ceiling-rough-in", extra_ld=[faq_ld(FAQS + PLANNING_FAQS + [q for x in SERVICES for q in SVC_FAQS[x["slug"]]])])

for a in AREAS_LIST:
    pts = "".join(f'<div class="point"><b>{esc(t)}</b><span>{esc(d)}</span></div>' for t, d in a["points"])
    items = AREA_FAQ_EXTRA.get(a["slug"], []) + [FAQS[i] for i in a["faq"]]
    others = "".join(f'<a class="btn btn-line btn-sm" href="/areas/{o["slug"]}/">{o["name"]}</a>' for o in AREAS_LIST if o["slug"] != a["slug"])
    body = f"""<section class="page-hero"><img src="{img(a["hero"])}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Areas / {esc(a["name"])}</div><div class="eyebrow">{esc(a["name"])}</div>
<h1>{esc(a["title"])}</h1><p>{esc(a["lead"])}</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.6)" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section>
<section class="section"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:18px"><div class="eyebrow">One Build in {esc(a["name"])}</div>
<h2 class="h2">Four licensed trades. One crew.</h2><p class="lead" style="margin:0">{esc(a["intro"])}</p></div>
<div class="points">{pts}</div>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">Services in {esc(a["name"])}</div><h2 class="h2">What we build here.</h2></div>
{svc_cards([SVC[x] for x in a["services"]])}
</div></section>
{extra_section(*AREA_EXTRA[a["slug"]]) if a["slug"] in AREA_EXTRA else ""}
{area_svc_section(a["slug"])}
{"" if a["slug"] in BORO_SVC["kitchens"] else f'<section class="section"><div class="wrap"><div class="section-head"><div class="eyebrow">How it runs</div><h2 class="h2">Built in the right order in {esc(a["name"])}.</h2></div>{STEPS}<div style="margin-top:44px">{WHY}</div></div></section>'}
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Our Work</div><h2 class="h2">Recent projects.</h2></div>
{gallery(a["gallery"], wide=[a["gallery"][0]])}
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions</div><h2 class="h2">Common questions from {esc(a["name"])} clients.</h2></div>
{faq_html(items)}
<p style="margin-top:22px"><a href="/faq/" style="color:var(--accent);font-weight:700">See all questions →</a></p>
</div></section>
{hood_links(a["slug"])}
<section class="section" style="padding:56px 0"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">Other areas we serve</div><div class="btn-row">{others}</div></div></section>
{cta(bg=a["hero"])}"""
    page(f'/areas/{a["slug"]}/', f'{a["title"]} | One Build NYC',
         (a["lead"] + " Call (888) 781-7547.") if len(a["lead"]) < 138 else a["lead"],
         body, og=a["hero"], extra_ld=[faq_ld(items), local_ld(f'/areas/{a["slug"]}/', BORO_FULL[a["slug"]])])


# ---------------------------------------------------------------- neighborhoods
def hood_svc_section(h, bo):
    b = bo["slug"]
    if b not in BORO_SVC["kitchens"]: return ""
    cards = "".join(f'<div class="point"><h3 style="font-size:19px;margin:0">{BORO_SVC_LABEL[k]} in {esc(bo["name"])}</h3><span>{esc(BORO_SVC[k][b])}</span><a href="/services/{k}/" style="color:var(--accent);font-weight:700;font-size:15px">{BORO_SVC_LABEL[k]} →</a></div>' for k in ("kitchens","bathrooms"))
    return f'''<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Kitchens &amp; bathrooms</div><h2 class="h2">Kitchen and bathroom work around {esc(h["name"])}.</h2></div>
<div class="points" style="grid-template-columns:repeat(auto-fit,minmax(300px,1fr))">{cards}</div>
{area_landing_links(b)}
</div></section>'''
SEG_NAMES.update({x["slug"]: x["name"] for x in AREAS_LIST})
for h in HOODS:
    bo = next(x for x in AREAS_LIST if x["slug"] == h["borough"])
    pts = "".join(f'<div class="point"><b>{esc(t)}</b><span>{esc(d)}</span></div>' for t, d in h["points"])
    paras = "".join(f'<p class="lead" style="margin:0">{esc(p_)}</p>' for p_ in h["intro"])
    sibs = "".join(f'<a class="btn btn-line btn-sm" href="/areas/{o["borough"]}/{o["slug"]}/">{esc(o["name"])}</a>' for o in HOODS if o["borough"] == h["borough"] and o["slug"] != h["slug"])
    coop = '<p style="margin:0">Renovating in a co-op or condo? See <a href="/services/co-op-condo-renovation/" style="color:var(--accent);font-weight:700">how we handle board approvals</a>.</p>'
    body = f"""<section class="page-hero"><img src="{img(h["hero"])}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/areas/{bo["slug"]}/">{esc(bo["name"])}</a> / {esc(h["name"])}</div><div class="eyebrow">{esc(h["name"])}, {esc(bo["name"])}</div>
<h1>{esc(h["name"])} Renovation Contractor</h1><p>{esc(h["lead"])}</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.6)" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section>
<section class="section"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:18px"><div class="eyebrow">Renovating in {esc(h["name"])}</div>
<h2 class="h2">What the buildings here ask for.</h2>{paras}{coop}</div>
<div class="points">{pts}</div>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">Services in {esc(h["name"])}</div><h2 class="h2">Four licensed trades, one contract.</h2></div>
{svc_cards([SVC[x] for x in h["services"]])}
</div></section>
{hood_svc_section(h, bo)}
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">How it runs</div><h2 class="h2">From walkthrough to handoff in {esc(h["name"])}.</h2></div>
{STEPS}
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Our Work</div><h2 class="h2">Project photos.</h2></div>
{gallery(HOOD_GALLERY, wide=[HOOD_GALLERY[0]])}
<div style="margin-top:28px"><a class="btn btn-line" href="/work/">See all projects</a></div>
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions</div><h2 class="h2">{esc(h["name"])} renovation questions.</h2></div>
{faq_html(h["faq"])}
</div></section>
<section class="section" style="padding:56px 0"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">Nearby in {esc(bo["name"])}</div><div class="btn-row"><a class="btn btn-line btn-sm" href="/areas/{bo["slug"]}/">All of {esc(bo["name"])}</a>{sibs}</div></div></section>
{cta(bg=h["hero"])}"""
    title = f'{h["name"]} Renovation Contractor | One Build NYC'
    desc = h["lead"] if len(h["lead"]) <= 158 else h["lead"][:155].rsplit(" ", 1)[0] + "…"
    page(f'/areas/{bo["slug"]}/{h["slug"]}/', title, desc, body, og=h["hero"], extra_ld=[faq_ld(h["faq"]), local_ld(f'/areas/{bo["slug"]}/{h["slug"]}/', f'{h["name"]}, {bo["name"]}', "Place", BORO_FULL[bo["slug"]])])

# ---------------------------------------------------------------- co-op / condo page
coop_body = f"""<section class="page-hero"><img src="{img("beamed-kitchen")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/services/">Services</a> / Co-op &amp; Condo Renovation</div><div class="eyebrow">Co-op &amp; Condo Renovation</div>
<h1>Co-op &amp; Condo Renovation in NYC</h1><p>Board packages, alteration agreements, insurance certificates, DOB filings and licensed trades, handled by one company.</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.6)" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section>
<section class="section"><div class="wrap split">
<div style="display:flex;flex-direction:column;gap:18px"><div class="eyebrow">Why buildings are different</div>
<h2 class="h2">The building is a party to your renovation.</h2>
<p class="lead" style="margin:0">In a co-op or condo, the board and managing agent approve your plans before work starts, set the hours your crew can work, decide when the freight elevator is yours, and hold a deposit until the job is signed off. A leak or a dust complaint becomes the building's problem, which is why boards look hard at who is doing the plumbing and electrical.</p>
<p class="lead" style="margin:0">At One Build NYC, construction, licensed plumbing, licensed electrical and low-voltage work are under one contract. That means one insurance package, one set of license documents and one contact for the managing agent.</p></div>
<div class="points">
<div class="point"><b>Board package</b><span>Plans, scope, schedule, licenses and insurance certificates assembled for the managing agent and the building's reviewing architect.</span></div>
<div class="point"><b>DOB filings</b><span>Plumbing and electrical permits filed by licensed professionals; structural or layout changes filed with drawings.</span></div>
<div class="point"><b>Building rules</b><span>Work hours, elevator bookings, hallway protection and debris removal planned before demo.</span></div>
<div class="point"><b>Close-out</b><span>Inspections, sign-offs and the paperwork the board needs to return your deposit.</span></div>
</div></div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">How it runs</div><h2 class="h2">From alteration agreement to sign-off.</h2></div>
<ol class="steps">
<li><span class="n">I</span><b>Walkthrough</b><span>Every trade looks at the space, the risers and the alteration agreement with you.</span></li>
<li><span class="n">II</span><b>Plans &amp; proposal</b><span>Layout checked against building rules such as wet-over-dry, then one scope and price.</span></li>
<li><span class="n">III</span><b>Board &amp; DOB</b><span>Board package submitted; asbestos assessment and DOB filings prepared once the board signs off.</span></li>
<li><span class="n">IV</span><b>Build</b><span>Demolition, rough-in, inspections and finishes inside the building's hours.</span></li>
<li><span class="n">V</span><b>Sign-off</b><span>Final inspections, building walk-through and close-out documents.</span></li>
</ol>
<p style="margin-top:28px">More detail: <a href="/blog/nyc-co-op-condo-renovation-alteration-process/" style="color:var(--accent);font-weight:700">the NYC co-op and condo alteration process</a> and <a href="/blog/condo-renovation-contractor-nyc/" style="color:var(--accent);font-weight:700">how to hire a condo renovation contractor</a>.</p>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Services</div><h2 class="h2">What we build in co-ops and condos.</h2></div>
{svc_cards([SVC[x] for x in ["kitchens","bathrooms","gut-renovations","plumbing","electrical","lighting-control"]])}
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions</div><h2 class="h2">Co-op and condo renovation questions.</h2></div>
{faq_html(COOP_FAQ)}
<p style="margin-top:22px">Sources: <a href="https://www.nyc.gov/site/buildings/dob/project-requirements-asbestos.page" rel="noopener">NYC DOB asbestos requirements</a>, <a href="https://www.nyc.gov/assets/buildings/pdf/co-op_board-sn.pdf" rel="noopener">DOB service notice on condo/co-op board stakeholders</a>.</p>
</div></section>
<section class="section" style="padding:56px 0"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">Neighborhoods</div><div class="btn-row">{"".join(f'<a class="btn btn-line btn-sm" href="/areas/{h["borough"]}/{h["slug"]}/">{esc(h["name"])}</a>' for h in HOODS)}</div></div></section>
{cta(bg="beamed-kitchen")}"""
page("/services/co-op-condo-renovation/", "Co-op & Condo Renovation Contractor NYC | One Build NYC",
     "Co-op and condo renovations in NYC: board packages, alteration agreements, COIs, DOB filings and licensed plumbing and electrical under one contract.",
     coop_body, og="beamed-kitchen", extra_ld=[faq_ld(COOP_FAQ),
     {"@context":"https://schema.org","@type":"Service","name":"Co-op & Condo Renovation","url":DOMAIN+"/services/co-op-condo-renovation/",
      "provider":{"@type":"HomeAndConstructionBusiness","name":"One Build NYC","url":DOMAIN,"telephone":"+1-888-781-7547"},
      "areaServed":["Manhattan","Brooklyn","Queens","Staten Island"]}])

# ---------------------------------------------------------------- landing pages (service + borough, specialty)
SEG_NAMES.update({x["slug"]: x["name"] for x in SERVICES})
for L in LANDINGS:
    missing = [n for n in L["gallery"] + [L["hero"]] if n not in ALT]
    assert not missing, (L["path"], missing)
    secs = "".join(f'<h2>{esc(h)}</h2>' + "".join(f"<p>{esc(x)}</p>" for x in paras) for h, paras in L["sections"])
    inc = "".join(f"<li>{esc(x)}</li>" for x in L["includes"])
    crumbs = '<a href="/">Home</a> / <a href="/services/">Services</a> / '
    parent = L["path"].strip("/").split("/")
    if len(parent) == 3:
        crumbs += f'<a href="/services/{parent[1]}/">{esc(SVC[parent[1]]["name"])}</a> / '
    crumbs += esc(L["title"])
    reads = " · ".join(f'<a href="{u}" style="color:var(--accent);font-weight:700">{esc(n)}</a>' for n, u in L["reads"])
    hoods = "".join(f'<a class="btn btn-line btn-sm" href="{u}">{esc(n)}</a>' for n, u in L["areas"])
    sibs = "".join(f'<a class="btn btn-line btn-sm" href="{o["path"]}">{esc(o["title"])}</a>' for o in LANDINGS if o["path"] != L["path"])
    body = f"""<section class="page-hero"><img src="{img(L["hero"])}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs">{crumbs}</div><div class="eyebrow">{esc(L["kicker"])}</div>
<h1>{esc(L["title"])}</h1><p>{esc(L["lead"])}</p>
<div class="btn-row" style="margin-top:26px"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" style="color:#fff;border-color:rgba(255,255,255,.6)" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div>
</div></section>
<section class="section"><div class="wrap split" style="align-items:flex-start">
<article class="article" style="flex:1 1 560px">{secs}
<p>Planning guides: {reads}</p></article>
<div style="flex:0 1 380px"><h3 style="font-size:13px;font-weight:800;letter-spacing:.2em;text-transform:uppercase;color:var(--accent);margin-bottom:18px">What's included</h3><ul class="checklist">{inc}</ul></div>
</div></section>
<section class="section alt"><div class="wrap">
<div class="section-head"><div class="eyebrow">Our Work</div><h2 class="h2">Project photos.</h2></div>
{gallery(L["gallery"], wide=[L["gallery"][0]])}
<div style="margin-top:28px"><a class="btn btn-line" href="/work/">See all projects</a></div>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">How it runs</div><h2 class="h2">Built in the right order, the first time.</h2></div>
{STEPS}
</div></section>
<section class="section alt"><div class="wrap" style="max-width:900px">
<div class="section-head"><div class="eyebrow">Questions &amp; Answers</div><h2 class="h2">{esc(L["title"])} questions.</h2></div>
{faq_html(L["faq"])}
<p style="margin-top:22px"><a href="/faq/" style="color:var(--accent);font-weight:700">See all questions &amp; answers →</a></p>
</div></section>
<section class="section"><div class="wrap">
<div class="section-head"><div class="eyebrow">Related Services</div><h2 class="h2">Usually part of the same project.</h2></div>
{svc_cards([SVC[x] for x in L["related"]])}
</div></section>
<section class="section" style="padding:0 0 56px"><div class="wrap"><div class="eyebrow" style="margin-bottom:16px">Neighborhoods</div><div class="btn-row">{hoods}</div>
<div class="eyebrow" style="margin:28px 0 16px">More popular projects</div><div class="btn-row">{sibs}</div></div></section>
{cta(bg=L["hero"])}"""
    svc_ld = {"@context":"https://schema.org","@type":"Service","name":L["title"],"serviceType":L["kicker"],"description":L["lead"],
              "url":DOMAIN + L["path"],"provider":{"@type":"HomeAndConstructionBusiness","name":"One Build NYC","url":DOMAIN,"telephone":"+1-888-781-7547"},
              "areaServed":[{"@type":"AdministrativeArea","name":a} for a in L["area"]]}
    lds = [svc_ld, faq_ld(L["faq"])]
    if len(L["area"]) == 1:
        lds.append(local_ld(L["path"], L["area"][0] + ", New York, NY"))
    SEO_TITLES[L["path"]] = L["seo_title"]
    page(L["path"], L["title"] + " | One Build NYC", L["desc"], body, og=L["hero"], extra_ld=lds)

# ---------------------------------------------------------------- instagram link-in-bio
IG_PHOTOS = ["zellige-bath-freestanding-tub","blue-shaker-kitchen-waterfall-peninsula","bay-window-shades-after","marble-shower","white-shaker-kitchen","panel-rough-in-wood-studs"]
def _ig_btn(href, label, sub="", main=False):
    return f'<a class="ig-btn{" main" if main else ""}" href="{href}"><b>{label}</b>{f"<span>{sub}</span>" if sub else ""}</a>'
ig_body = f"""<div class="ig">
<a class="ig-brand" href="/"><span class="brand-mark">1</span><span><b>One Build NYC</b><small>Design-build renovation · NYC</small></span></a>
<p class="ig-tag">Licensed contractors, plumbers, electricians and smart home under one contract. NYC HIC License #621290.</p>
<div class="ig-links">
{_ig_btn("/contact/?src=instagram", "Book a walkthrough", "Every trade at one visit", True)}
{_ig_btn(f"tel:{PHONE_TEL}", f"Call {PHONE_DISPLAY}")}
{_ig_btn(f"mailto:{EMAIL}", "Email us", EMAIL)}
{_ig_btn("/work/", "See our projects", "Kitchens, baths, full renovations")}
{_ig_btn("/services/co-op-condo-renovation/", "Co-op &amp; condo renovation", "Board packages and DOB filings handled")}
</div>
<h2 class="ig-h">Services</h2>
<div class="ig-chips">{"".join(f'<a href="/services/{x}/">{esc(SVC[x]["name"])}</a>' for x in ["kitchens","bathrooms","gut-renovations","smart-home","lighting-control","window-treatments","home-theater","electrical","plumbing"])}</div>
<h2 class="ig-h">Recent work</h2>
<a class="ig-grid" href="/work/">{"".join(f'<img src="{img(n)}" alt="{esc(ALT[n])}" loading="lazy">' for n in IG_PHOTOS)}</a>
<h2 class="ig-h">Latest guides</h2>
<div class="ig-links">{"".join(_ig_btn(f'/blog/{p_["slug"]}/', esc(p_["title"])) for p_ in sorted(POSTS, key=lambda x: x["date"], reverse=True)[:3])}</div>
<h2 class="ig-h">Where we work</h2>
<div class="ig-chips">{"".join(f'<a href="/areas/{a["slug"]}/">{esc(a["name"])}</a>' for a in AREAS_LIST)}</div>
<p class="ig-foot"><a href="/">onebuildnyc.com</a></p>
</div>"""
page("/ig/", "One Build NYC | Links", "Book a walkthrough, call, or see projects from One Build NYC, a design-build renovation company in New York City.", ig_body, og="led-wall-lounge", minimal=True)

# ---------------------------------------------------------------- blog
def _blog_partner(pst):
    hit = pst["services"][:1]
    if not hit or hit[0] not in PARTNER: return ""
    u, what = PARTNER[hit[0]]
    return f'<p style="margin:28px 0;padding:18px 22px;border-left:4px solid var(--accent);background:rgba(154,88,36,.07)">The {what} side of this is handled by our sister company <a href="{NYCS}{u}" style="color:var(--accent);font-weight:700">NYC Shades &amp; Lights</a>. One Build does the construction, framing and pre-wire around it.</p>'

_FAQ_H2 = re.compile(r"<h2>(FAQ|FAQs|Frequently asked questions|Questions people ask|Common questions)[^<]*</h2>(.*?)(?=<h2>|$)", re.S | re.I)
def _strip_tags(x): return html.unescape(re.sub(r"<[^>]+>", "", x)).strip()
def post_faq(body_html):
    """FAQPage items from the visible FAQ section of a post: each <h3> question and the paragraphs under it."""
    m = _FAQ_H2.search(body_html or "")
    if not m: return []
    items = []
    for q, a in re.findall(r"<h3>(.*?)</h3>(.*?)(?=<h3>|$)", m.group(2), re.S):
        q, a = _strip_tags(q), " ".join(_strip_tags(x) for x in re.findall(r"<p>(.*?)</p>", a, re.S))
        if q.endswith("?") and a: items.append((q, a))
    return items if len(items) >= 2 else []

import datetime as _dt
def _fmt(d): return _dt.date.fromisoformat(d).strftime("%B %-d, %Y")
def _para(x):
    if isinstance(x, tuple) and x[0] == "ul":
        return '<ul class="checklist" style="grid-template-columns:1fr;margin:8px 0 22px">' + "".join(f"<li>{esc(i)}</li>" for i in x[1]) + "</ul>"
    return f"<p>{esc(x)}</p>"
def post_card(pst):
    return f"""<a class="card" href="/blog/{pst["slug"]}/"><div class="ph"><img src="{img(pst["hero"])}" alt="{esc(ALT[pst["hero"]])}" loading="lazy"></div>
<div class="body"><span class="kicker">{_fmt(pst["date"])}</span><h3>{esc(pst["title"])}</h3><p>{esc(pst["desc"])}</p><span class="more">Read article →</span></div></a>"""

POST_FAQ_EXTRA = {
 "nyc-co-op-condo-renovation-alteration-process": [COOP_FAQ[0], COOP_FAQ[2], COOP_FAQ[3], COOP_FAQ[4]],
 "bathroom-renovation-order-of-trades": [FAQS[5], SVC_FAQS["bathrooms"][1], SVC_FAQS["bathrooms"][2], FAQS[1]],
 "what-to-prewire-before-drywall": [FAQS[8], SVC_FAQS["smart-home"][1], SVC_FAQS["smart-home"][2], SVC_FAQS["smart-home"][4]],
}
for pst in POSTS:
    if pst["hero"] not in ALT: pst["hero"] = "vaulted-scaffolding"
    pst["services"] = [x for x in pst["services"] if x in SVC] or ["renovations"]
    if pst.get("body_html"):
        secs = pst["body_html"]
    else:
        secs = "".join(f"<h2>{esc(h)}</h2>" + "".join(_para(x) for x in paras) for h, paras in pst["sections"])
    xfaq = POST_FAQ_EXTRA.get(pst["slug"], [])
    if xfaq: secs += "<h2>FAQ</h2>" + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in xfaq)
    more = [o for o in POSTS if o["slug"] != pst["slug"]][:3]
    lead = f'<p class="lead">{esc(pst["intro"])}</p>' if pst.get("intro") else ""
    body = f"""<section class="page-hero" style="min-height:420px"><img src="{img(pst["hero"])}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / <a href="/blog/">Blog</a></div><div class="eyebrow">{_fmt(pst["date"])}</div>
<h1>{esc(pst["title"])}</h1><p>{esc(pst["desc"])}</p></div></section>
<section class="section"><div class="wrap"><article class="article">{lead}{secs}
{_blog_partner(pst)}<div class="article-cta"><b>Planning a project?</b><span>One Build NYC brings licensed contractors, plumbers, electricians and automation specialists to one walkthrough.</span><div class="btn-row"><a class="btn btn-accent" href="/contact/">Book a Walkthrough</a><a class="btn btn-line" href="tel:{PHONE_TEL}">Call {PHONE_DISPLAY}</a></div></div>
</article></div></section>
<section class="section alt"><div class="wrap"><div class="section-head"><div class="eyebrow">Related Services</div><h2 class="h2">Where this applies.</h2></div>{svc_cards([SVC[x] for x in pst["services"]][:3])}</div></section>
<section class="section"><div class="wrap"><div class="section-head"><div class="eyebrow">More from the blog</div></div><div class="grid g3">{"".join(post_card(o) for o in more)}</div></div></section>"""
    art = {"@context":"https://schema.org","@type":"BlogPosting","headline":pst["title"],"description":pst["desc"],
           "datePublished":pst["date"],"dateModified":pst.get("updated", pst["date"]),"image":DOMAIN + img(pst["hero"]),
           "author":{"@type":"Organization","name":"One Build NYC"},"publisher":{"@type":"Organization","name":"One Build NYC"},
           "mainEntityOfPage":f'{DOMAIN}/blog/{pst["slug"]}/'}
    pfaq = post_faq(pst.get("body_html")) or xfaq
    page(f'/blog/{pst["slug"]}/', pst["title"] if len(pst["title"]) > 48 else f'{pst["title"]} | One Build NYC', pst["desc"], body, active="blog", og=pst["hero"], extra_ld=[art] + ([faq_ld(pfaq)] if pfaq else []))

blog_idx = f"""<section class="page-hero" style="min-height:380px"><img src="{img("vaulted-scaffolding")}" alt="" fetchpriority="high"><div class="wrap">
<div class="crumbs"><a href="/">Home</a> / Blog</div><div class="eyebrow">Blog</div>
<h1>Notes from the job site.</h1><p>How renovations actually get built in New York City, Long Island and Westchester: permits, sequencing, technology and what to plan before the walls close.</p></div></section>
<section class="section"><div class="wrap"><div class="grid g3">{"".join(post_card(p_) for p_ in POSTS)}</div></div></section>
{cta()}"""
page("/blog/", "NYC Renovation Blog | One Build NYC", "Practical guides on NYC renovations, co-op and condo alterations, kitchens, bathrooms, permits and construction sequencing.", blog_idx, active="blog", og="vaulted-scaffolding")

thanks = f'''<section class="section" style="min-height:60vh;display:flex;align-items:center"><div class="wrap" style="display:flex;flex-direction:column;gap:20px;max-width:760px">
<div class="eyebrow">Thank you</div><h1 class="h2">We got your request.</h1>
<p class="lead" style="margin:0">We'll call you shortly to schedule the walkthrough. Need us sooner? Call <a href="tel:{PHONE_TEL}" style="color:var(--accent);font-weight:700">{PHONE_DISPLAY}</a>.</p>
<div><a class="btn btn-line" href="/work/">See our work</a></div></div></section>'''
page("/thank-you/", "Thank You | One Build NYC", "Thanks for contacting One Build NYC.", thanks, noindex=True)

# ---------------------------------------------------------------- 404, sitemap, robots, favicon
nf = '''<section class="section" style="min-height:60vh"><div class="wrap" style="display:flex;flex-direction:column;gap:20px">
<div class="eyebrow">404</div><h1 class="h2">That page isn't here.</h1><div><a class="btn btn-accent" href="/">Go home</a></div></div></section>'''
page("/404/", "Page not found | One Build NYC", "Page not found.", nf, noindex=True)
os.replace(os.path.join(ROOT, "404", "index.html"), os.path.join(ROOT, "404.html")); os.rmdir(os.path.join(ROOT, "404"))
PAGES.remove("/404/"); PAGES.remove("/thank-you/")

with open(os.path.join(ROOT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
            "".join(f"  <url><loc>{DOMAIN}{p}</loc><lastmod>{BUILD_DATE}</lastmod></url>\n" for p in PAGES) + "</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\nDisallow: /social/\nSitemap: {DOMAIN}/sitemap.xml\n")
with open(os.path.join(ROOT, "assets", "favicon.svg"), "w") as f:
    f.write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" fill="#F2EFEA"/><rect x="6" y="6" width="52" height="52" fill="none" stroke="#9A5824" stroke-width="5"/><text x="32" y="45" font-family="Georgia,serif" font-size="36" text-anchor="middle" fill="#9A5824">1</text></svg>')
print("built", len(PAGES), "pages")
