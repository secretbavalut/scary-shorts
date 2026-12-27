#!/bin/bash
# bash kit/host.sh file.mp4 name.mp4 : puts the file on the "media" branch and prints its public link.
# The branch is one commit holding only the 6 newest videos, so the repository stays small.
set -e
F=$(realpath "$1"); R=$(git -C "$(dirname "$0")" rev-parse --show-toplevel); U=$(git -C "$R" remote get-url origin); T=$(mktemp -d)
if git -C "$R" fetch -q --depth 1 origin media 2>/dev/null; then git -C "$R" archive FETCH_HEAD | tar x -C $T; fi
cp "$F" "$T/$2"; cd $T; ls -1 *.mp4 | sort | head -n -6 | xargs -r rm --
git init -q -b media; git add -A; git -c user.name=scary-shorts -c user.email=noreply@anthropic.com commit -qm "Videos waiting to be published"; git push -q --force "$U" media:media
echo "https://raw.githubusercontent.com/secretbavalut/scary-shorts/$(git rev-parse HEAD)/$2"
