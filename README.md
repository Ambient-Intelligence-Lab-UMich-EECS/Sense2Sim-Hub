# Sense2Sim Hub

https://ambient-intelligence-lab-umich-eecs.github.io/Sense2Sim-Hub/

The pages every Sense2Sim paper page links to:

- `index.html`: the first page of Sense2Sim. A scroll-driven scene (the opening of the paper sites) leads to the Sensing Universe, the 3D assets, the Sensing World and the thirteen paper simulators. `tools/make-hub.py` makes it from a paper site's `opening/index.html` and `tools/papers.json`.
- `pages/universe/`: the Sensing Universe, the SenseWeaver knowledge base of sensing papers, as a map, a graph and a table.
- `pages/world/`: the Sensing World, everyday spaces in 3-D, each with the papers that sense in it.
- `semantic/`: the search by meaning used by both pages; it runs in the browser and loads after the page is ready.

The 3-D models come from the SenseWeaver asset pack; their credits and licences are in `CREDITS.md`.
