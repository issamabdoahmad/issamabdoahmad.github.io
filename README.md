# issamabdoahmad.com

Personal website of Issam Abdo Ahmad, in English and French, hosted free on GitHub Pages.

The pages are generated. Do not edit the `.html` files by hand, because the next build overwrites them.

1. Edit the text in `_src/build.py`. Every sentence is written as `T("English", "Français")`.
2. Run `python3 _src/build.py`.
3. Commit and push. The site updates in a minute or two.

| To change | Edit |
|---|---|
| Any text, link or price | `_src/build.py` |
| The next hike | the `NEXT_HIKES` list in `_src/build.py` (empty means the section is hidden) |
| Colours and layout | `assets/style.css` |
| Interactive parts | `assets/site.js` |
| CV file | replace `assets/docs/cv.pdf`, same file name |
| Unemployment data | `assets/data/unemployment-quebec-ontario.csv` (Statistics Canada, table 14-10-0327-01) |
| Link preview images | `python3 _src/images.py` |

Keep `CNAME` and `google229d0d86ad0c3923.html`: they connect the domain and Google Search Console.

The previous design is saved under the git tag `before-redesign`.
