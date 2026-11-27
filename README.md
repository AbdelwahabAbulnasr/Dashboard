Next steps 

1. pick the enterprise and the client, write 6 to 10 questions, and map each to a chart. Everything below depends on this, and it becomes half of your report.

2. Define your tables. From the questions, work out which fields you need. List the tables and how they link (e.g. which column in one table points to another). Draw this as a small diagram; it's also good report material.

3. Create the data. Build the Excel files with realistic values. Aim for enough rows that trends and comparisons look meaningful, not 5 rows per table. Keep the values plausible, since the TAs will notice random-looking data.

4. Load it into SQLite. Write your loading script so it reads the Excel files and fills the database. Then check the database with a viewer (like DB Browser for SQLite) to confirm the tables and links look right before building anything on top.

5. Get a minimal Flask server running. Start with just one page that loads and one endpoint that returns real data from the database. Check that endpoint in the browser by visiting its URL, and confirm you can see the JSON.

6. Get one amCharts chart working end to end. Download amCharts 5 into static/js/, link it from your page, and make a single chart that fetches from your endpoint. This is the riskiest step, because it proves the whole chain (database, server, browser, chart) works.

7. Add the remaining charts one at a time. Each one follows the same pattern as step 6: endpoint, then chart function, then the container on the page. Take a screenshot as each one works, so your report snapshots are ready.

8. Add the controls. Now implement the dropdowns, radio buttons, and checkboxes that filter data or show and hide charts, matching what you documented in the design phase.

9. Style and arrange the layout. Do this last, once the content is stable, so you don't redo it.

10. Report and handoff. Assemble the PDF (design details, snapshots, commented code, data table screenshots, future work), write how_to_run, and test the whole app from a fresh copy of the folder.


### Folder Structure
project/
├── app.py
├── api/            # endpoints
├── database/       # .db file, load script
├── data/excel/
├── templates/
└── static/