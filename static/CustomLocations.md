# Jyotish Query
## Custom Locations

If comparing Jyotish query charts with applications you are familiar with you may need to compare the Longitude and Latitude lookups to make sure they match. 

If you can't find the location you want in OpenStreetMap (which is what Jyotish Query uses) it's possible to create your own location record.

- in Name/City field enter a custom name - don't bother clicking Lookup.
- Enter the longitude and latitude. You can use any of these three formats
  - 120W22  40N20
  - -120:22 40:20
  - -120.3666 40.3333
- Enter nominal UTC timezone - this can be overriden in the New Chart dialog for timezones and Daylight Saving values that require adjustment if they have changed since the birth time of the native.
## Location names and duplicates

- **Lookup tidies the name.** Whatever you type (`portland,or`, `Portland, Oregon`…), Lookup replaces it with a short name in English: place, state or province, country &mdash; for example **Portland, OR, USA**, **Toronto, ON, Canada**, **Kolkata, West Bengal, India**. The USA, Canada and Australia use the state/province code; other countries the full name. The full address found is shown underneath so you can check it is the right place. You can still change the name before saving.
- **Saving the same spot twice.** If a location with exactly the same latitude and longitude is already saved, you are asked whether to use that one, save the new name as a second name for the same spot, or cancel. Locations whose coordinates differ at all are always saved as separate locations, without asking &mdash; even a small shift in longitude or latitude moves the ascendant.
- **A name already used elsewhere.** A name already saved for different coordinates (in any capitalisation) can't be used again &mdash; choose another name.
- **Renaming.** Atlas &gt; Locations &gt; Edit, then change the name (or click Lookup to get the tidy name) and save: the location is renamed, and every chart using it follows.
- **Finding a location.** Atlas &gt; Locations has a search box: type part of a name or a coordinate and press Search (or Enter); every word must appear in the name or coordinates, e.g. `port usa` or `45.52`. The count of matches shows below it; Clear brings back the full list. The search stays in place while you edit or delete entries from the results.
- **Favorites.** Tick **Favorite** (the last column of Atlas &gt; Locations) for the places you use most &mdash; as many as you like. Favorites are listed first, with a ★, in every location list: New Chart, the transit controls, Transits Control, Muhurta, Prashna Location and the Ephemeris Report, and at the top of Atlas &gt; Locations itself. Untick to put a place back in alphabetical order. Renaming, editing or merging a favorite keeps it a favorite.
- **Tidy up duplicates.** Atlas &gt; Locations &gt; *Tidy up duplicates…* lists locations saved more than once at exactly the same coordinates. Pick the name to keep in each group and press Merge (or Merge all): charts using the other names are moved to it &mdash; their own coordinates don't change &mdash; and the extra entries are removed.
