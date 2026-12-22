cd /home/claude/build && npx esbuild src/main.js --bundle --minify --format=iife --alias:postprocessing=./src/stub/pp.js --outfile=../tour_wt/tour/tour.js --log-level=warning
