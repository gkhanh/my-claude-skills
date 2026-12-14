// Used when the repo has Node (frontend or JS tooling).
// Setup: npm i -D @commitlint/cli @commitlint/config-conventional husky
//        npx husky init && echo 'npx --no -- commitlint --edit "$1"' > .husky/commit-msg
export default {
  extends: ['@commitlint/config-conventional'],
  rules: {
    'header-max-length': [2, 'always', 72],
    // Fill with this repo's modules/services, then switch level 1 -> 2 to enforce.
    'scope-enum': [1, 'always', [{{COMMIT_SCOPES_LIST}}]],
  },
};
