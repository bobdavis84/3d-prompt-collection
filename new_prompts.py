#!/usr/bin/env python3
"""Append five new, distinct 3D evaluation prompts (64-68) to the collection.

Structure and voice follow the existing repo conventions:
- prompts.json entries: {"title": ..., "prompt": ...}
- README.md entries: anchor + collapsed <details> block with a ```text fence
New prompts extend the numbering (64+) under a new section,
"Render-Standard Showcases", and are written as still-image / short-clip
evaluation briefs that stress photorealism, PBR materials, ray tracing,
volumetrics, lens physics, and explicit composition - the axes the existing
Three.js world prompts do not directly evaluate.
"""

import json
from pathlib import Path

ROOT = Path("/workspace")

# ---------------------------------------------------------------------------
# The five new prompts
# ---------------------------------------------------------------------------

PROMPTS = [
    {
        "title": "Titanium Chronograph - Studio Product Visualization",
        "category": "product visualization",
        "style": "photorealistic commercial product render",
        "prompt": """Create a flagship-tier photorealistic studio product render of a single luxury mechanical chronograph wristwatch, presented as one hero still frame suitable for evaluating an AI renderer's material, lighting and lens fidelity. This must not be a generic watch icon, a flat lay of many watches, a low-detail game asset or an over-lit plastic-looking mockup. It is one timepiece, obsessively considered, photographed as if by a top-tier commercial studio.

SUBJECT AND MICRO-DETAIL
- The watch: a 41 mm brushed-titanium chronograph with a stepped ceramic bezel, three sub-dials (running seconds at 6, 30-minute totalizer at 3, 12-hour totalizer at 9), applied polished steel hour markers, skeletonized blued-steel hands, and a sapphire crystal with visible double anti-reflective coating (a faint violet-green ghost reflection ringing the glass edge).
- The dial is a sunburst guilloché pattern in deep slate blue; the engine-turned grooves must catch light as fine radial streaks that shift across the surface, not a painted-on texture.
- Case finishing contrast is the core material story: vertically brushed titanium on the flanks, high-polish chamfers along the lugs, bead-blasted recesses around the pushers, and knurled crown edges crisp enough to read individually.
- The bracelet: five-piece titanium links with micro-scratches, faint skin-oil sheen on the polished center links, and clasp engraving legible at close range. One link shows a tiny machining burr - imperfection sells realism.
- Engraved caseback text and movement glimpses may appear only as subtle hints in reflections; no exploded-view diagram styling.

MATERIALS AND RENDER TECHNICALS
- Full PBR workflow: anisotropic brushed-metal shaders on titanium and steel with correct tangent-direction highlights, clearcoat on the ceramic bezel, physically accurate IOR ~1.77 sapphire glass with refraction through the crystal slightly displacing the dial beneath it, and caustic light focusing onto the first bracelet link where the crystal concentrates the key light.
- Ray-traced reflections with full global illumination required: the watch reflects the softbox geometry of the unseen studio in its polished chamfers - visible rectangular catch-light shapes, never random HDR blur. Shadows are contact-hard near the feet and fall off into penumbra within millimeters.
- Subsurface behavior on the rubber-lined underside of the strap keeper, and thin-film iridescence on the heat-blued hands (deep blue shifting to violet at grazing angles).

LIGHTING
- Three-point studio setup rendered invisible but readable in results: a large rectangular softbox overhead-left giving a long gradient down the case flank, a narrow strip reflector on the right lifting the bezel edge, and a low hard kicker behind rimming the crown and the watch's silhouette against the backdrop.
- Ratio approximately 4:1 key-to-fill; the scene is bright and clean, never moody-black. A single dramatic moment: the kicker catches one sub-dial hand and throws a razor-thin shadow of it across the dial face.

COMPOSITION AND CAMERA
- Camera: 100 mm macro lens equivalent, f/2.8, focused precisely on the 12-hour sub-dial and applied marker nearest the viewer; the far lug and background bracelet links dissolve into creamy bokeh with slightly busy, circular highlights typical of a fast macro.
- Angle: three-quarter hero view from roughly 30 degrees above the dial plane, watch standing at a natural worn curve on a low matte-black acrylic riser so a soft dark mirror reflection anchors it to the ground.
- Framing: tight - the bezel nearly touches the left and top frame edges; negative space reserved lower-right for implied headline text. Rule-of-thirds placement with the crown pointing toward the lower-right corner.
- Lens character: gentle pincushion at frame edges, barely perceptible chromatic aberration (<1 px) on the highest-contrast polished lug highlight, no vignette crush - shadows stay open.

ENVIRONMENT AND BACKDROP
- Seamless dark graphite cyclorama sweeping to black at the top of frame; a whisper of volumetric atmospheric haze catching the kicker beam as a faint diagonal light shaft behind the watch. No props, no water splashes, no floating rocks, no explosions.
- Surface beneath the riser: fine-grain matte stone, visible only in the bottom inch of frame, giving scale texture against the metal.

QUALITY BAR
- Photorealistic commercial standard: dust specks and a single fingerprint smudge permitted on the crystal for honesty; zero plastic sheen, zero uniform noise reduction, zero duplicated textures. Render should hold up to 100% zoom inspection of every edge chamfer.""",
    },
    {
        "title": "The Cartographer's Desk - Stylized Realism Diorama",
        "category": "stylized realism still-life / diorama",
        "style": "gigantic-miniature tilt-shift diorama, warm storybook realism",
        "prompt": """Create a stylized-realism 3D render of a fantasy cartographer's workbench reimagined as a living miniature world - the desk itself is the landscape - evaluated as a single cinematic still frame. The aesthetic sits between photoreal materials and toy-like proportions: everything physically believable in surface quality yet gently exaggerated in shape, like a stop-motion set built by master craftspeople. This must not be a flat vector illustration, a cluttered unlit prop scan, or a cold hyperreal museum shot. It is a warm, inhabited tiny world that invites the eye to wander for a full minute.

SUBJECT AND STORY BEATS
- Center stage: an enormous unfurled hand-drawn map of a fictional archipelago, ink lines with visible quill pressure variation, tea-stained parchment edges curling upward with real paper thickness, held flat at its corners by four objects repurposed as 'set dressing': a brass compass, a half-eaten honey cake on a ceramic plate, a sealed letter, and a sleeping fox curled directly on top of the map's northern peninsula.
- Around the map, the desk becomes a cityscape of craft: stacked leather-bound atlases with cracked spines and gilt titles, a melting candle stub beside a stack of coins, an armillary sphere, dried flower specimens, a spilled pot of indigo ink whose puddle reflects the candle flame, a magnifying glass through which a small region of the map appears genuinely enlarged and refracted.
- A secret detail layer rewards inspection: a family of three tiny paper-folded cranes perched on the atlas stack, one mid-hop with wings spread; a beetle crossing the parchment edge; a second, older map half-visible beneath the main one showing a different coastline.
- The fox is the emotional anchor: stylized-realistic fur groomed in soft clumps, ear fuzz backlit to translucency, breathing subtly compressed pose, one twitched ear, whiskers catching rim light.

MATERIALS AND RENDER TECHNICALS
- PBR throughout with tactile roughness variety: matte nap on leather, waxy sheen on parchment, specular hotspots on wet ink, crystalline sparkle in the honey cake's glaze, oxidized patina gradients on brass, and wax that reads semi-translucent where the candle flame passes through it.
- Subsurface scattering on the parchment (edges glow amber where backlit), the fox ears, and the candle's wax body; cloth simulation freeze-frame on a linen rag draped off the desk edge with one hanging thread.
- Ray-traced bounce and global illumination: warm candlelight bleeding orange into the underside of the armillary rings and the map's folds; the ink puddle gives a sharp local mirror reflection of the flame and window.

LIGHTING
- Mixed-source storytelling: a single dominant warm key from a beeswax candle at frame left (flicker frozen mid-rise, motion blur absent), balanced by cool blue-violet moonlight entering from a tall window behind camera-right, raking across the desk at a low angle and laying long diagonal bar shadows from the window mullions across the map.
- Practical accents: a small oil lamp glinting inside the brass compass glass; faint volumetric haze makes both the candle plume and the moonbeam visible as soft shafts; dust motes drift suspended in the beam.
- Contrast kept rich but readable - shadows retain color (violet, not black); highlights on gold leaf warm without clipping. Where the magnifying glass focuses the candlelight onto parchment, render a believable concentrated hot spot with tiny focused-caustic brightness rather than a flat white blob.

COMPOSITION AND CAMERA
- Camera: 50 mm prime equivalent at roughly 35 degrees above the desk, positioned at the seated cartographer's eye height - the viewer IS the occupant of the chair.
- Camera aperture equivalent f/2.8 for the tilt-shift style shallow depth of field: a horizontal focus band across the central map and the fox; the foreground candle and background shelf blur into smooth painterly bokeh with slightly swirly edges, mimicking an axis-tilted lens; overall impression of a miniature model even though proportions are already toy-like.
- Lens character: faint lateral chromatic aberration (sub-pixel red-cyan fringing) on the highest-contrast brass highlights, keeping the diorama feeling optically photographed rather than digitally composited.
- Framing: strong diagonal from the lower-left candle to the upper-right window light; the map occupies the central two-thirds; a rolled scroll cuts across the bottom-left corner as a framing device. Aspect 4:3, intimate rather than epic.

ENVIRONMENT CONTEXT
- Beyond the focal desk, softly defocused: shelves of rolled maps tied with ribbon, jars of pigment, hanging dried herbs, a celestial globe, and rain beginning on the window glass - individual droplets with refracted light points, a few trails.
- Palette: amber, umber and indigo with brass accents; cozy nocturnal workshop mood, storybook but physically grounded.

QUALITY BAR
- Every object must survive close crop: stitching on book spines, wood grain in the desk surface with knife marks and ring stains, irregular ink bleed at letterforms. Stylized silhouette, realistic surface - the signature tension of modern high-end stylized realism.""",
    },
    {
        "title": "Cathedral of the Deep - Underwater Architectural Environment",
        "category": "environmental scene",
        "style": "cinematic photoreal environment, solarpunk-gothic fusion",
        "prompt": """Create a photoreal underwater environmental render of a flooded neo-gothic cathedral standing intact beneath the ocean - a single wide cinematic still designed to test atmosphere-through-volume, complex light transport, and large-scale composition. This must not be a murky green soup, a video-game skybox, a shipwreck cliché with shipping containers, or a flat cartoon reef. It is a vast submerged interior-of-exterior space where architecture and marine ecology have coexisted for a century.

SUBJECT AND ARCHITECTURAL SPECIFICS
- The nave: a 60-meter flooded gothic cathedral seen from below the transept floor level looking up along the main axis - clustered colonnettes, ribbed vaulting with missing sections revealing the sea 'sky' above, flying buttresses readable as silhouettes through the water haze, and the great west rose window intact, its stained glass still vivid (cobalt, ruby, gold) filtering shafts of colored light onto the floor.
- Time's evidence everywhere: centuries of coral growth encrusting columns in species-distinct forms (brain coral boulders at the bases, delicate sea fans fluttering from capitals in the current), shell beds lining step risers, kelp forests erupting through the collapsed choir roof, a school of silver jack fish spiraling around the central tower pier, two sea turtles gliding under the vaults, and shafts of sunlight reaching all the way to the mosaic floor - a geometric pavement pattern partially scoured bare, partially buried in white sand dunes that ripple with the current.
- Human-scale memory: a bronze bell fallen from the tower lying tilted in the sand, a stone angel statue missing an arm, barnacled iron candle stands, and shoals of tiny fry sheltering in the statue's drapery folds. Keep it reverent, not spooky - this is a thriving drowned garden, not a horror set.

MATERIALS AND RENDER TECHNICALS
- Wet stone realism: limestone under water renders softer and warmer than its dry counterpart - use PBR roughness tuned for biofilm-slicked surfaces, with normal-mapped erosion carving the moldings' lower halves more than their tops.
- Caustics are the hero effect: animated-looking rippled light networks projected across every horizontal surface - floor, column shoulders, the rose window's sill - strongest directly beneath the surface openings, fading with depth.
- Volumetric god rays: multiple shafts penetrating from the surface far above, scattering through plankton density, bending slightly at thermal-layer boundaries, each shaft visibly narrowing as it descends and picking out drifting particulate matter.
- Subsurface scattering on jellyfish bells and sea-fan polyps; translucent kelp blades backlit to emerald glow; specular shimmer on the distant water surface ceiling, distorted by wave action into a moving quilt of light.
- Ray-traced global illumination tinted by the water volume: everything distant shifts cyan-blue with depth-graded distance fog (denser and darker below, brighter near the surface), while light passing through the rose window paints saturated color pools that mix additively with the caustic network.

LIGHTING
- Single natural source: late-morning sun high and slightly behind the structure, producing backlight through the nave - silhouetted buttresses, glowing kelp edges, and the famous 'cathedral light' effect amplified by stained glass. Fill comes entirely from scattered blue ambient and bounced caustics.
- Contrast plan: bright ceiling zone, luminous mid-nave shafts, deep serene shadow in the crypt-level foreground where bioluminescent organisms dot the darkness with faint teal pinpricks - readable, never crushed.

COMPOSITION AND CAMERA
- Camera: wide-angle 24 mm equivalent at approximately f/8, positioned low near the floor among sand ripples, tilted upward along the nave axis - heroic vertical perspective exaggerating the vault height; slight barrel distortion acceptable and appropriate for the underwater housing look.
- Underwater lens character: softened micro-contrast compared to aerial photography, faint magenta-green chromatic aberration at frame edges, suspended particles in the focal plane adding depth cues, no heavy vignette.
- Framing: the rose window placed at upper third dead-center as the compositional destination; columns form converging leading lines; a diver silhouette - small, one percent of frame height, fins angled mid-kick near the north aisle - provides scale and narrative without stealing focus; a whale's shadow may cross the surface ceiling as a barely-readable shape; foreground coral edges fall just outside critical focus into soft aquatic bokeh.
- Aspect 16:9, one continuous unbroken space - no compositing seams, no floating geometry, seabed extends beyond all frame edges.

QUALITY BAR
- The render should communicate silence, sanctity and ecological reclamation simultaneously. Inspectable detail at every depth tier: macro-legible coral polyps in the foreground, readable tracery on distant windows, and correct light attenuation making the far end of the nave fade into blue mystery rather than blackness.""",
    },
    {
        "title": "The Clockwork Aviary Keeper - Character Render",
        "category": "character render",
        "style": "cinematic stylized realism, clockwork-fantasy costume design",
        "prompt": """Create a portfolio-grade cinematic character render of an original character: the Clockwork Aviary Keeper - a young inventor who tends a menagerie of mechanical songbirds - presented as a single portrait-frame still that evaluates facial realism, costume material storytelling, and character lighting. This must not be a mannequin pose, a fantasy armor stock model, a doll-faced anime conversion, or a character lost inside a busy scene. The person is unmistakably the subject; every prop exists to reveal who they are.

CHARACTER SPECIFICS
- A androgynous keeper in their early twenties, warm brown skin, short cropped hair with a few escaped braids, faint smudge of brass polish along one jaw, calm amused expression mid-glance toward something just off-camera left - the micro-story being a bird that has just landed nearby.
- Eyes: the technical showcase - ray-traced iris with fibrous detail and collarette, wet corneal specular from two distinct sources (key and sky fill), visible limbal rings, and subtle capillary patterns in the sclera; eyelash shadows falling on the cheekbones.
- Skin: subsurface scattering tuned for warmth at the ears, nostrils and lips where thin tissue transmits light; peach-fuzz rimmed by backlight; pores, faint asymmetry and a small scar through one eyebrow - no airbrushed plastic finish.
- Wardrobe layers tell the trade: a long oiled-leather apron burnished at the hips from tool friction, rolled canvas sleeves, a vest with dozens of custom pockets holding screwdrivers, tweezers and winding keys, brass-rimmed magnifying goggles pushed up on the forehead (each lens showing slight refraction of the brow beneath), fingerless gloves with conductive-thread embroidery, and a bandolier of tiny seed-oil vials that catch light like stained glass.
- The birds: three clockwork songbirds in different states - one perched on the raised forearm with articulated feather plates mid-ruffle, wings half-open revealing jeweled movement gears through an open chest panel; one in blurred mid-flight crossing the foreground (motion blur consistent with shutter speed); one disassembled on a shoulder-mounted perch tray awaiting service, its mainspring coiled beside tiny screws.

MATERIALS AND RENDER TECHNICALS
- PBR material separation is the grading core: matte leather grain vs. satin canvas weave vs. polished brass vs. oiled steel feathers vs. glass lenses - each with correct roughness curves and anisotropy where brushed.
- Feather plates: laser-etched metal with micro-serrations, iridescent thin-film tint at grazing angles (oil-slick blues and bronzes), edges worn shiny where handled.
- Fabric: visible individual threads at sleeve rolls, apron creases holding embedded brass dust, slight translucency where the key light passes through rolled cuffs.
- Grooming: flyaways and baby hairs breaking the silhouette against the backlight; apron straps pressing fabric into shoulders with believable weight.
- Light transport: ray-traced global illumination tints the canvas vest warm where it faces the cedar workbench, and the magnifying-goggle lenses throw small focused caustic hotspots onto the apron when the sun crosses them.

LIGHTING
- Golden-hour workshop context: a strong warm key from a setting sun through a giant window at frame right, raking across the face in classic Rembrandt fashion (small triangle of light under the far eye), balanced by cool skylight fill from above-left; practical bonus light - the warm glow of a soldering lamp off-frame below, lifting chin and apron details with orange bounce.
- Volumetric: gentle dust haze in the window beam, glittering around the flying bird's trajectory; rim light separating hair, shoulders and wing edges from the background.
- Lighting mood: diligent, tender, quietly magical - never horror-dark, never flat beauty-dish bland.

COMPOSITION AND CAMERA
- Camera: 85 mm portrait prime equivalent, f/2.0, waist-up framing, focused on the near eye with critical sharpness degrading smoothly - the forearm bird softly resolved, the background aviary dissolving into layered bokeh.
- Perspective at eye level, subject occupying the right two-thirds facing the empty left third where the incoming bird's flight path leads the gaze; rule-of-thirds intersections land on the eye and the perched bird's head.
- Lens character: gentle falloff, minimal barrel distortion, faint longitudinal chromatic aberration in out-of-focus highlights (green fringing toward centers, magenta toward edges), no heavy vignetting.

BACKGROUND CONTEXT (defocused but meaningful)
- A vast Victorian-glasshouse aviary: copper-framed paned dome receding into blur, hanging brass cages with sleeping mechanical birds glinting as occasional bokeh spark points, climbing ivy silhouettes, and dusk sky visible through the glass panes grading from amber horizon to deep blue zenith.
- Depth staging: foreground blurred wing, sharp character plane, mid-ground workbench hints, far dome - four readable depth layers.

QUALITY BAR
- The image must pass the squint test as one clear hero silhouette, and reward ten seconds of inspection as a catalog of craftsmanship - gear teeth, stitch counts, skin pores and wear patterns all consistent with a person who has done this work for years. Stylized-realism grade: emotionally warm, technically photographic.""",
    },
    {
        "title": "Terrace House in the Cloud Forest - Architectural Visualization",
        "category": "architectural rendering",
        "style": "photoreal archviz, tropical brutalism meets biophilic design",
        "prompt": """Create a photoreal architectural visualization of an original residence - a terraced concrete-and-timber house stepping down a steep cloud-forest mountainside - rendered as a single golden-morning still that tests an AI renderer's handling of architecture, vegetation, atmospheric depth and human presence. This must not be a floating white cube, a stock villa with a pool, a sci-fi megastructure, or a lifeless CAD daylight study. It is a building that appears genuinely grown into its slope, lived-in, and photographed by an architectural photographer at the perfect hour.

ARCHITECTURE AND MATERIAL SPECIFICS
- Form: four cast-in-place concrete terraces descending the hillside like stepped platforms, each cantilevered over the one below with visible board-form markups in the concrete (timber grain imprint, tie-rod holes, pour lines); upper volumes clad in charred cedar (shou sugi ban) with wire-brushed texture; extensive sliding screens of woven brass mesh that glow like lanterns where morning light passes through them.
- Structure legibility: exposed glulam roof beams, weathering steel columns rusting to a stable burnt-orange patina, glass balustrades with minimal stainless standoffs, external switchback stair with precast treads and planted troughs between every fifth step, and a rain-chain draining from each terrace gutter into a rock basin.
- Openings and depth: floor-to-ceiling sliding glass fully retracted on the south face revealing a real interior - oak floors, a wood stove with a kettle, bookshelves, linen curtains stirring, a dog asleep in a light patch - the interior must read as designed space, not black glass.
- Biophilic integration: mature ferns cascading from trough planters, a tree trunk passing deliberately through a cut-out terrace slab with a detailed collar joint, moss gradients on north-facing concrete, bromeliads clustered on cedar cladding, and root systems of slope trees gripping retaining walls.

MATERIALS AND RENDER TECHNICALS
- Physically-based (PBR) aging: concrete with efflorescence streaks and algae bloom in sheltered quadrants, cedar graying on sun-exposed faces versus near-black char retained in sheltered grain, brass mesh with uneven tarnish fingerprints near handrails - weathering mapped correctly to exposure, which is the hallmark of credible archviz.
- Glass behavior: correct Fresnel response - reflective at grazing angles, transparent head-on, with faint green edge tint in thick panes and micro-imperfections; no uniform mirror windows. Where sun passes through balustrade and greenhouse glazing onto wet stone pavers, render small focused caustic ripples rather than flat bright patches.
- Global illumination and soft shadows via ray-traced path tracing: interreflection bouncing warm cedar tones onto adjacent concrete, ambient occlusion pooling under cantilevers, and the staircase casting a precise repeating rhythm of shadows across the lowest terrace.
- Vegetation rendering: instanced foliage with subsurface-translucent leaves glowing where backlit, wind-consistent orientation (all fronds leaning slightly downslope-catch of morning breeze), and depth-of-field-independent sharpness in the mid-ground canopy.
- Atmospheric volume: true volumetric light scattering makes the low sunbeams visible as they rake through mist between the ridges; no flat skybox gradients.

LIGHTING AND ATMOSPHERE
- Early golden hour from frame left: low sun raking the facade, igniting the brass screens into a warm shimmer, throwing long terrace shadows down the slope; opposite side filled by cool sky ambience.
- Cloud forest behavior is the atmosphere hero: mist rolling through the valley behind the house in layered banks, partially swallowing distant ridges (correct aerial perspective - desaturated, blue-shifted, flattening with distance), sunbeams diffusing through vapor, and condensation beading on railings and glass where night air met warm morning.
- A thin smoke trail from the chimney drifts downslope, selling both wind direction and occupancy.

COMPOSITION AND CAMERA
- Camera: 35 mm tilt-shift lens equivalent with slight upward tilt corrected (verticals confidently upright, architectural convention respected), positioned on the opposite slope at mid-height so the house reads against sky and mist rather than ground.
- Focal length choice keeps the whole stepped massing legible while preserving depth compression between foreground canopy leaves, the house, and three receding ridge lines.
- Framing: house placed on the right-third vertical, its descending terraces forming a strong diagonal toward lower-left; a foreground branch with backlit leaves arcs across the upper-left corner as a natural frame, rendered just out of focus into soft bokeh; the far valley and rising mist own the left negative space.
- A figure for scale and story: a resident on the second terrace in profile, watering can in hand, paused mid-step - small but sharp, establishing the 4-meter terrace heights convincingly.
- Depth of field deep but not infinite: f/8 equivalent - architecture tack-sharp, immediate foreground branch softly out, distant ridges hazed by atmosphere rather than blur.
- Lens character: clean tilt-shift rendering with no barrel distortion, negligible lateral chromatic aberration (a sub-pixel violet fringe permitted only at extreme frame corners on the highest-contrast metal edges), sensor-level micro-contrast throughout.
- Aspect 3:2, horizon deliberately omitted from frame edges; no people parking cars, no drone-eye fisheye, no nighttime fake-glow clichés.

QUALITY BAR
- Judge-worthy archviz standard: straight verticals, honest materials, coherent construction logic (drainage, structure, access all make sense), vegetation specific to montane tropical ecology, and light that feels like one exact moment at one exact place. The final image should be indistinguishable from a professional photograph of a completed building.""",
    },
]

# ---------------------------------------------------------------------------
# Update prompts.json
# ---------------------------------------------------------------------------

pj_path = ROOT / "prompts.json"
data = json.loads(pj_path.read_text(encoding="utf-8"))
existing_titles = {p["title"] for p in data["prompts"]}
for entry in PROMPTS:
    assert entry["title"] not in existing_titles, entry["title"]
    data["prompts"].append({"title": entry["title"], "prompt": entry["prompt"].strip()})
pj_path.write_text(json.dumps(data, ensure_ascii=False, indent=4) + "\n", encoding="utf-8")
print("prompts.json now has", len(data["prompts"]), "prompts")

# ---------------------------------------------------------------------------
# Update README.md
# ---------------------------------------------------------------------------

readme_path = ROOT / "README.md"
readme = readme_path.read_text(encoding="utf-8")

# 1) Section table row
old_table_row = "| [Elemental and Cosmic Finale](#elemental-and-cosmic-finale) | 60-63 | 4 |\n"
new_section_row = old_table_row + "| [Render-Standard Showcases](#render-standard-showcases) | 64-68 | 5 |\n"
assert old_table_row in readme
readme = readme.replace(old_table_row, new_section_row, 1)

# 2) Quick index addition (after the Elemental and Cosmic Finale index block)
index_anchor = "| 63 | [Billion-Piece Space Elevator Dawn Climb](#prompt-63) |\n"
assert index_anchor in readme
new_index = index_anchor + """
### Render-Standard Showcases

| # | Title |
|---:|---|
| 64 | [Titanium Chronograph - Studio Product Visualization](#prompt-64) |
| 65 | [The Cartographer's Desk - Stylized Realism Diorama](#prompt-65) |
| 66 | [Cathedral of the Deep - Underwater Architectural Environment](#prompt-66) |
| 67 | [The Clockwork Aviary Keeper - Character Render](#prompt-67) |
| 68 | [Terrace House in the Cloud Forest - Architectural Visualization](#prompt-68) |
"""
readme = readme.replace(index_anchor, new_index, 1)

# 3) Append the prompt bodies at the end of the file
start_num = 64
blocks = []
for i, entry in enumerate(PROMPTS):
    num = start_num + i
    blocks.append(
        f'<a id="prompt-{num:02d}"></a>\n\n'
        f"<details>\n"
        f"<summary><strong>{num}. {entry['title']}</strong></summary>\n\n"
        f"```text\n{entry['prompt'].strip()}\n```\n\n"
        f"</details>\n"
    )
section_md = "\n## Render-Standard Showcases\n\n" + "\n".join(blocks)
if not readme.endswith("\n"):
    readme += "\n"
readme += section_md
readme_path.write_text(readme, encoding="utf-8")
print("README.md updated")
