# SVG regression tests

Run bash tests/run.sh /path/to/Darkly against a clean source tree. Exercise all
three IDs, all four frame paths and each normal, solid, opaque and translucent
selector. Keep the intentionally unexpected artwork test. If adding Qt render
tests, sample the outermost pixels along straight runs and allow antialiasing
at rounded corners. The desktop widget contains an extra exterior shadow.
