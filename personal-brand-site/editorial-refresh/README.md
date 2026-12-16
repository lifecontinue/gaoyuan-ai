# Gao Yuan site editorial refresh

Independently authored CSS and component changes, inspired by the information hierarchy visible in the public index of https://news.aicjh.cn/en. The live reference returned HTTP 403 in the execution environment; no third-party CSS or brand assets are included.

`build.py` uses the exact existing HTML for each page as input and injects the shared tokens and page-specific CSS. The directory gets a progressively enhanced filter (with a full list for no-JS readers); the original weekly/essay/room/music/board scripts and dependencies stay intact. Run `python build.py` next to the source files:

| Input | Page | SHA-1 |
| --- | --- | --- |
| home.html | / | 65b4a21b082df86187e306f57c7f95f3da2170da |
| room.html | /study-room.html | 461f3e268e43f7b17eb2fcd3a8dc8aded072daaa |
| essay.html | /essay.html | 1d13b7cea0793957f1f7c10a441799ba39d42721 |
| about.html | /about.html | 900c1ea2c9eed0fd491544ad304c8878c3bc3c43 |
| practice.html | /practice/ | 9b731901c4fc44ef8f29b976e7aa1c85db306629 |
| weekly.html | /weekly/ | f81dcd0b17c5237ee29200908ec5ecac0f35f753 |
| white.html | /collab-whiteboard.html | d09f672cae7fa683338189ef89e509ec339826fc |
| synthOrigin.html | gaoyuan-web-audio-synth.vercel.app/ | 3d7a7a73285b8ef663af05d12fe4c1bf3a1e7f1e |

`out/home`, `out/weekly`, `out/white`, and `out/synth` are separately deployed static overlays. Do not redeploy the base site; keep its assets, existing routes, app storage origins, and the matching paths. `verify.py` checks original scripts and dependencies, project links, and the weekly chart and archive structure.
