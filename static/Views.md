# Jyotish Query
## Views

The **Chart | Transits | Both** switch in the toolbar (or under the main chart &mdash; Settings &gt; Interface Tweaks &gt; View Switch Position; shown once a chart is loaded) changes what the main chart wheel is showing; the current view is highlighted in gold. One click or tap switches views.

- **Chart** — the natal chart. This is the default view when a chart is loaded.
- **Transits** — replaces the natal planet positions on the wheel with the transit planets, using the same ascendant/houses as the natal chart. Planet speeds are shown, and the strength/affliction Analysis can be run against the transit positions.
- **Both** (Chart & Transits) — shows the natal chart with the transit planets overlaid, so you can see conjunctions/aspects between the two at a glance. Analysis here lists conjunctions/aspects within 5° rather than scoring strength, in three sections: Transit over Natal, Natal over Transit, and Transit over Transit (the transit planets among themselves).
- **Analysis** (toolbar) — the Analysis popover has three tabs, **Chart**, **Transits** and **Chart & Transits**, and opens on the tab for the current view. You can switch tabs without changing the view. The Transits tabs use the current transit date/time (now, unless you have moved it with the transit control bar).
- **Ephemeris Report** (Tools menu) — a standalone planet-position table for a location and date range, independent of whatever chart is currently loaded. Useful for scanning planetary positions/speeds over a span of days without stepping through them one at a time.

Once a Transits or Chart & Transits view is on screen (or the Divisional panel is set to Transit), a control bar appears directly below the chart (or above it, or under Dasha Periods &mdash; see Settings &gt; Interface Tweaks &gt; Transit Control Position): **Now**, the transit **date and time** (shown, not typed), the **unit** buttons (**Sec / Min / Hour / Day / Month / Year**), and a **slider** and **&#9664; &#9654;** arrows that move the transit forward or back by that unit, and underneath it a **search** for saved locations and the transit **location** list. The transit date/time/location carries over from whatever was last set (or defaults to now and the chart's own location the first time). See the Transit Control help topic for details.

### Chart Editor (Tools &gt; Edit Current Chart (Rectify))

Changes the date, time and place of the chart on screen while you watch every panel &mdash; chart, divisional chart, Rashi Data, Dasha Periods and the Analysis popover &mdash; follow along. Useful for rectifying a birth time, or fine-tuning a Muhurta.

- The transit control bar turns into the editor (teal edge, title *Editing: name*), wherever Settings &gt; Interface Tweaks &gt; Transit Control Position puts it, and the chart shows an **Edit** watermark. The editor works in the Chart view only; the Chart | Transits | Both switch is paused until you close it.
- **Now**, the **unit** buttons (second to year), the **slider** and **&#9664; &#9654;**, the location **search** and **list** all change the chart itself. The UTC offset follows the location's time zone for the date, daylight saving included (unless the chart has a manual UTC override). The date and time are shown, not typed: to type an exact moment, use the **Edit** button in the Charts list instead.
- **Save** overwrites the saved chart. **Save as…** asks for a name and saves a new chart, leaving the original as it was &mdash; you then carry on editing the copy. **Cancel** throws the changes away and shows the saved chart again (it says **Close** when there is nothing unsaved).
- Opening another chart, New Chart, Muhurta Build or Prashna while there are unsaved changes asks first.

### Prashna (toolbar button)

Draws the chart of this moment &mdash; the moment the question is asked &mdash; at your **Prashna Location**, chosen once in **Settings &gt; Prashna Location** from your saved locations. The time is the current time at that place, whatever time zone your phone or computer is set to.

- The chart is titled *Prashna* and is not saved. To keep it, open **Tools &gt; Edit Current Chart (Rectify)** and use **Save as…** (you can also adjust the time or place there first).
- If no Prashna Location is set, or it has been removed from the Atlas, Settings opens so you can pick one. Renaming the location in the Atlas keeps it as your Prashna Location.

