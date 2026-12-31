# AtlasDeltaV
A generator for Delta V maps for the Atlas family of rockets (or others with the stage-and-a-half design)

The included generateGraph function generates the map when run. The arguments for that function are as follows:

- mdry2: Dry mass of the entire stage WITHOUT the booster skirt attached (t)
- mpropt: Total propellant mass for the stage (t)
- isp2: Vacuum Isp of the stage without the booster skirt (s)
- thr2: Vacuum thrust of the stage without the booster (kN)
- mdry1: Dry mass of the entire stage WITH the booster skirt still attached (t)
- isp1: Vacuum Isp of the stage including the booster skirt (s)
- thr1: Vacuum thrust of the stage including the booster skirt (kN)
- rname: Name of stage (for the title of the graph)

When run as downloaded, Delta V maps for the Atlas LV-3A, SLV-3B/C/D, and Atlas II are generated, based on the usage of the Bluedog Design Bureau Bossart parts and the JNSQ (2.7x) system in Kerbal Space Program.
