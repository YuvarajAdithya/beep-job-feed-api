# Notes
- City aliases and duplicate matching were case-sensitive; normalized them before comparing.
- Experience parsing picked the last number in a range; changed it to use the minimum.
- Added a fresher-only by default search with city and title filters, newest-first sorting, and a JSON GET /jobs endpoint.
- Kept the scope to the backend. Tested locally and deployed on Render. Verified the live Pune analyst search returned Data Analyst (J156).
