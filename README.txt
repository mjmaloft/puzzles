MJM ALOFT PUZZLES - public puzzle website
==========================================

What this folder is
-------------------
A complete website that anyone can open in one tap (no Claude account,
no sign-in, no app):

  index.html   The gallery: newest puzzle up top, all puzzles below,
               and "make a puzzle from your own photo".
  play.html    The puzzle itself. play.html#gull-lake-docks opens that
               puzzle; play.html alone lets people use their own photo
               or clip (it stays on their device).
  puzzles.js   The list of puzzles. Edit this to add new ones.
  clips/       The puzzle clips (H.264 MP4) and gallery stills (JPG).

The puzzle player also has a Record button and a "Play & record"
option that saves a vertical 1080x1920 video of the solve for Shorts
(works best in Chrome or Edge on a computer).

"Rotate pieces" on the setup card (off by default) starts every piece
turned at random. Tap or click turns a piece a quarter turn; R and
Shift+R do the same on a keyboard. Pieces only lock when upright, and
wiggle when they are in the right spot but turned the wrong way.

Putting it online (pick one, both are free)
-------------------------------------------
Option A - Netlify Drop (fastest, about 2 minutes)
  1. Go to https://app.netlify.com/drop
  2. Drag this whole MJM_Aloft_Puzzles_Site folder onto the page.
  3. It gives you a web address right away. Sign up (free) so the
     site stays up, then you can rename it, e.g.
     mjm-aloft-puzzles.netlify.app
  To update later: drag the folder onto the site's Deploys page again.

Option B - GitHub Pages
  1. Sign in to GitHub (or make a free account).
  2. New repository, name it mjm-aloft-puzzles, Public.
  3. "uploading an existing file" > drag in everything in this folder
     (keep the clips folder) > Commit changes.
  4. Settings > Pages > Source: Deploy from a branch, Branch: main,
     folder / (root) > Save.
  5. A minute later it is live at
     https://<your-github-name>.github.io/mjm-aloft-puzzles/

Adding a puzzle for a new video
-------------------------------
  1. A short clip (5-10 s, one continuous shot, H.264 MP4, under about
     10 MB) and a still frame (JPG) go in the clips folder.
  2. Add an entry at the TOP of the list in puzzles.js (copy the
     existing one and change id, title, place, when, clip, poster,
     youtube link, pieces, shape).
     Phone photo: add  from: "phone".  Video with its own still puzzle:
     add  still: "<id of the still puzzle>"  and they share one card.
  3. Run  python3 tools/make_share.py  to make the puzzle's share page
     and preview picture (the s folder). Without it, sharing still works
     but the link shows the general site picture.
  4. Re-upload the folder.
  Claude can do steps 1-2 for each new video.

Linking from YouTube
--------------------
  - Long videos: put the play.html#<id> link near the top of the
    description, e.g. "Solve this flight as a puzzle: <link>".
  - Shorts: links in Shorts descriptions aren't clickable, so say
    "puzzle link on my channel page".
  - Channel page: add the gallery address as a channel link.
