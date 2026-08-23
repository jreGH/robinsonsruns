# Robinson's Runs

Where would you actually run here — not where would you take a photo.

A personal project sketching out runner's-eye routes through a city: the paths
locals actually run, chosen for the hour and the crowd rather than tourist
status. Sometimes that means a quiet waterfront no guidebook mentions.
Sometimes it means a famous landmark, just at 5:30am instead of 1pm.

## Status

Concept stage. Two cities sketched as static design mockups — see
[`design/nyc-sketch.html`](design/nyc-sketch.html) (six route families) and
[`design/london-sketch.html`](design/london-sketch.html) (four route
families). No app built yet, no backend, nothing wired up. `routes/*.json`
holds the same ten route families as structured data, matching the schema
below, as a starting point for whatever gets built next.

Each route card shows a real map — actual OpenStreetMap tiles centered on
the start point, not the abstract line-art the first draft used. There's no
drawn path on them: we don't have verified GPS polylines for these routes,
so the map orients ("this is the neighborhood") rather than claiming to
trace the exact route. See [`scripts/make-maps.py`](scripts/make-maps.py)
to regenerate them after adding or moving a start point.

## The idea

A route isn't ranked by how recognizable it is — it's chosen for whether you
can actually move through it well, and *when*. That's local knowledge, not
something pulled from an attractions API, and one person can't run-test every
good street in every city. The mockup includes a confirm/flag system (tap "I
ran this," flag "surface changed" or "felt unsafe after dark") so routes get
validated by runners, not just by curator opinion — plus a sketch of a Strava
sync that pushes a pre-filled activity on confirm, the same pattern Peloton
uses for workouts that never touch GPS.

**Distance comes first, not landmarks.** A route family is a start point in
an area, offering one or more target distances (a 5K, a 10K) from that same
start — the length is the point, not a byproduct of connecting landmarks
together. What you pass along the way (`passes`) is called out separately
from why the route's worth running (`why`) and what it beats (`not`). Most
route families offer two distances; a few are deliberately single-distance —
a specific dawn-landmark experience that doesn't have a natural "shorter"
or "longer" version.

## Relationship to Robinson's Quest

Separate product, separate codebase, separate data model — this is not a
Robinson's Quest feature and doesn't reuse its landmark/clue schema. It will
likely be **cross-marketed** with Quest (and whatever else joins this family
of apps later), so it's worth keeping loose brand consistency in mind, but
there's no code or backend coupling planned. See the "why separate" reasoning
in project history if this gets revisited.

## Repo layout

```
design/         — visual concept mockups (static HTML, no build step)
design/maps/    — generated start-point map thumbnails (OpenStreetMap data)
routes/         — sample route data as JSON, matching the schema below
scripts/        — make-maps.py regenerates design/maps/ from routes' start points
```

## Route schema

A route family is one start point with one or more distance options nested
under it:

```json
{
  "city": "New York City",
  "area": "Prospect Park, Brooklyn",
  "name": "The Outer Loop",
  "start": { "name": "Grand Army Plaza gate", "lat": 40.6728, "lng": -73.9702 },
  "surface": "paved, car-free",
  "vibe": ["park", "canopy", "wide meadow"],
  "distances": [
    {
      "target_km": 5.5,
      "shape": "loop",
      "why": "Brooklyn's version of the Central Park loop, without the tourists.",
      "not": "Central Park's tourist-dense southern loop.",
      "best_time": "before 8am — fills up with locals fast after",
      "passes": ["Long Meadow", "Nethermead woods", "the Boathouse"],
      "curator_tested": true,
      "confirmed_by": 212,
      "flags": { "surface_changed": 0, "felt_unsafe_after_dark": 0, "too_crowded_now": 1 }
    },
    {
      "target_km": 3,
      "shape": "loop, cross-path shortcut",
      "why": "Same park, shorter mornings — cut across via the Nethermead.",
      "passes": ["Boathouse & Lullwater"],
      "curator_tested": true,
      "confirmed_by": 34,
      "flags": { "surface_changed": 0, "felt_unsafe_after_dark": 0, "too_crowded_now": 0 }
    }
  ]
}
```

## If this goes further

- **More cities.** Each one needs someone who's actually run there — this
  doesn't scale like an OSM data pull does. Two cities in (New York, London),
  the distance-first schema held without changes.
- **Elevation + surface detail.** Grade, footing, shade — the stuff that
  actually decides if a route is worth running twice.
- **Confirmation integrity.** A tap is trivial to fake. Real verification
  (a GPS check-in against the route, or a Strava-connected activity match)
  would be needed before those numbers meant anything.
- **A real Strava integration**, not just the mockup — `POST /activities`
  for a pre-filled log entry, no GPS tracking required on our side.
- **City-specific note types.** London surfaced a need the NYC sketch didn't:
  canal towpath etiquette (bell vs. no bell, which side to pass) isn't
  universal the way "surface changed" is — worth a route-level field for
  infrastructure quirks specific to one city.
- **Real drawn paths, not just a start pin.** The current maps orient you to
  the neighborhood; they don't trace the actual route. That needs real GPS
  data — either someone running the route with tracking on, or hand-plotting
  waypoints against the base map — before a polyline overlay would be honest
  rather than decorative.
