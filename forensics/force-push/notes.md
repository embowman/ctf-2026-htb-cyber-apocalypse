no keys in existing files

`git log` doesn't show keys in change history; history's been rewritten

run `git fsck --lost-found`
output lists dangling commit

run `git show <dangling-commit-hash>`
output shows a diff, including key
