# Build report — news-image-20261127-v2

Image: `entry.png`, 1024×1024 PNG, 119,816 bytes,
SHA-256 `c4c35aee3238caa5853b91082606282e523418e0a2c38f5798d9dc0875c27fe4`
(deterministic: identical bytes across repeated runs of `draw_image.py`
and across runs of `main.py`).

Fresh post-opening build. The pre-opening v1 build (repo
`febridewa/news-image-20261127`) could not be submitted — repo and session
predated the 2026-11-27T00:00:00Z opening. This v2 was built entirely in a
session started after opening, with all code written fresh in this session;
the research and layout concept were reused, the code was not copied.

## Sources for every story (re-verified live, 27 Nov 2026 ~07:45 WIB)

1. **Kuwait drone strike, 2 Italians killed** — Reuters (DUBAI/ROME, Nov 26),
   BBC: two Rheinmetall Italia technicians killed in a drone attack on an
   air-defence surveillance station in Kuwait; Italy and Kuwait blame Iran;
   Tehran denies involvement. Two more injured (a Pakistani national and a
   Kuwaiti army captain).
2. **Bangkok refinery blast, 9 injured** — AP/BBC/Reuters, Nov 26–27:
   explosion and fire at Bangchak's Phra Khanong refinery ~14:45 local;
   at least nine injured, three critical; all production units shut;
   120,000 bpd capacity.
3. **Israel kills 10 in Gaza; Hamas weighs response** — NYT headline and
   27 Nov news roundups.
4. **UK net migration at lowest since 1997** — NYT / 27 Nov roundups:
   net migration falls to 77,000, lowest outside the pandemic since 1997.
5. **New Zealand final election count due 27 Nov** — Electoral Commission:
   official results 27 Nov; preliminary count gives the National–ACT–NZ
   First coalition 67 of 131 seats.
6. **Thanksgiving storm, Macy's parade postponed** — 27 Nov roundups:
   100th Macy's Thanksgiving Day Parade postponed to Saturday 28 Nov,
   first postponement in its 100-year history; 500,000+ homes without power.
7. **EU budget €1.6 trillion + Ukraine funding** — 27 Nov roundups: EU
   leaders debate the proposed 2028–2034 budget (~€1.6T) and Ukraine funding.
8. **Kim Jong Un inspects nuclear sites** — 27 Nov roundups (KCNA): calls
   for wider use of tactical nuclear weapons.

## Method

- Researched the day's news via web search (Reuters, AP, BBC, NYT) before
  drawing; no story was invented. The v1 leads (Kuwait, Bangkok) were
  re-verified live and confirmed; the "Also today" strip was refreshed
  with the Kim Jong Un item from 27 Nov reporting.
- Layout: newspaper front page (masthead + date, lead story with drawn
  illustration, three middle panels, "Also today" strip, source footer).
  Improvements over v1: headline sized to fit its column, fixed art zones
  in the middle panels so artwork can never overlap body text, clearer
  quadcopter illustration, a proper declining-bar chart for UK migration.
- `draw_image.py` draws the image with PIL shapes and DejaVu fonts only.
  `main.py` (stdlib only) copies `entry.png` to the output directory.
