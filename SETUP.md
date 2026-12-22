# Vedant’s GitHub profile

## Install

Extract the ZIP and copy its contents into the root of the existing notvedantt/notvedantt repository. Keep the .github folder. Review the README replacement before committing to main. Existing PNGs and studio.gif can stay in place. The new README uses different asset names.

For a static profile, copy just README.md and assets/. For daily updates, include all files and enable GitHub Actions. The Refresh profile workflow needs permission to push generated files to main. A protected branch may require the manual method below.

## Update progress

Edit profile.json to change the bio, current focus or projects. Keep bio and focus short enough to fit on one line. Each project needs an owner/repo, short description, language and icon. Choose radar, brain, chart or wave. Keep descriptions to three lines of 36 characters or fewer. The workflow updates the linked project cards after a push to main. Keep the two project markers in README.md.

The calendar refreshes daily at 05:17 UTC or from Actions → Refresh profile → Run workflow. It reads the public GitHub contribution calendar. The first three metrics cover the 365 days ending on the displayed date. The last metric counts contributions in the final 30 days. A streak counts consecutive days with at least one contribution. If GitHub changes its calendar markup or is unavailable, the workflow uses the saved snapshot and logs a warning.

To regenerate manually with Python 3.10 or later, run these commands from the repository root.

    python scripts/update.py

To also download current public activity, run

    python scripts/update.py --refresh

Commit the changed README, SVGs and scripts/activity.json.

## Change the room

The 8.4-second GIF plays independently. Its terminal is scripted. Replace assets/garage.gif directly or edit scripts/room.py and run

    python -m pip install Pillow
    python scripts/room.py

The renderer uses the supplied Hot Wheels image in scripts/hot-wheels.webp. F1 and Hot Wheels are trademarks of their respective owners. This personal design is unofficial.
