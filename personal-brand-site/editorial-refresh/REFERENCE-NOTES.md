# Source-informed editorial polish

Reference: Junhua's AI Circle Daily tutorial feed and the supplied production stylesheet `root-LBn5gcw3.css`. The supplied CSS is a bundled utility build plus component and theme rules; it is not included in this repository and the site never loads it.

Adopted ideas: cool surface hierarchy; restrained selection color; labeled rail bands; lightweight cards; short hover/press feedback and support for reduced motion. Kept Gao Yuan's serif headlines, chart data and behavior, instrument themes, drawing and login behavior, and existing URLs. No markup or page JavaScript is altered by this skin.

Run `python refresh.py` with the last deployed v1 pages saved under `in/<name>.html` as named in the script. Reuse the existing four isolated target projects and their existing exact routes. Do not redeploy the base site. Build checks make sure the only difference is the added style block and that the weekly and project directory structures remain present.
