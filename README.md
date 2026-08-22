# Robinson Runs

Where would you actually run here — not where would you take a photo.

A personal project sketching out runner's-eye routes through a city: the paths
locals actually run, chosen for the hour and the crowd rather than tourist
status. Sometimes that means a quiet waterfront no guidebook mentions.
Sometimes it means a famous landmark, just at 5:30am instead of 1pm.

## Status

Concept stage. One city sketched (New York, six routes) as a static design
mockup — see [`design/nyc-sketch.html`](design/nyc-sketch.html). No app built
yet, no backend, nothing wired up. `routes/*.json` holds the same six routes
as structured data, matching the schema below, as a starting point for
whatever gets built next.

## The idea

A route isn't ranked by how recognizable it is — it's chosen for whether you
can actually move through it well, and *when*. That's local knowledge, not
something pulled from an attractions API, and one person can't run-test every
good street in every city. The mockup includes a confirm/flag system (tap "I
ran this," flag "surface changed" or "felt unsafe after dark") so routes get
validated by runners, not just by curator opinion — plus a sketch of a Strava
sync that pushes a pre-filled activity on confirm, the same pattern Peloton
uses for workouts that never touch GPS.

## Relationship to Robinson's Quest

Separate product, separate codebase, separate data model — this is not a
Robinson's Quest feature and doesn't reuse its landmark/clue schema. It will
likely be **cross-marketed** with Quest (and whatever else joins this family
of apps later), so it's worth keeping loose brand consistency in mind, but
there's no code or backend coupling planned. See the "why separate" reasoning
in project history if this gets revisited.

## Repo layout

```
design/     — visual concept mockups (static HTML, no build step)
routes/     — sample route data as JSON, matching the schema below
```

## Route schema

```json
{
  "city": "New York City",
  "area": "Prospect Park, Brooklyn",
  "name": "The Outer Loop",
  "distance_km": 5.4,
  "shape": "loop",
  "surface": "paved, car-free",
  "elevation": "rolling",
  "start": { "name": "Grand Army Plaza gate", "lat": 40.6602, "lng": -73.9700 },
  "vibe": ["park", "canopy", "wide meadow"],
  "why": "Brooklyn's version of the Central Park loop, without the tourists.",
  "not": "Central Park's tourist-dense southern loop.",
  "best_time": "before 8am — fills up with locals fast after",
  "curator_tested": true,
  "confirmed_by": 212,
  "flags": { "surface_changed": 0, "felt_unsafe_after_dark": 0, "too_crowded_now": 1 }
}
```

## If this goes further

- **More cities.** Each one needs someone who's actually run there — this
  doesn't scale like an OSM data pull does.
- **Elevation + surface detail.** Grade, footing, shade — the stuff that
  actually decides if a route is worth running twice.
- **Confirmation integrity.** A tap is trivial to fake. Real verification
  (a GPS check-in against the route, or a Strava-connected activity match)
  would be needed before those numbers meant anything.
- **A real Strava integration**, not just the mockup — `POST /activities`
  for a pre-filled log entry, no GPS tracking required on our side.
