# Awesome MCP Servers [![Awesome](https://awesome.re/badge.svg)](https://awesome.re)

> A curated list of MCP servers. The repo, the package and the official MCP registry record of each one are checked every week.

A Model Context Protocol (MCP) server gives an AI assistant tools, such as a database, a browser or your calendar. This list holds servers that you run yourself, each with its source repository, its package and its license. The list is short on purpose: every entry is looked up again each week.

**Add your MCP server:**

1. Fork this repo and branch from `develop`.
2. Copy the template from [AGENTS.md](AGENTS.md) to `entries/<owner>-<repo>.toml` and fill it in.
3. Change no other file. `README.md` and `servers.json` are generated.
4. Open a pull request to `develop` titled `Add <server name>`.

A green PR is merged within 48 hours. No star, badge or backlink is needed. Hosted endpoint only? Use [awesome-remote-mcp-servers](https://github.com/NHTanvir/awesome-remote-mcp-servers).

**98 servers**, 64 of them in the official MCP registry. Last checked on 2026-12-28.

## Contents

- [Reference Servers](#reference-servers)
- [Code, CI and Docs](#code-ci-and-docs)
- [Browsers and Phones](#browsers-and-phones)
- [Databases](#databases)
- [Cloud and Infrastructure](#cloud-and-infrastructure)
- [Monitoring and Tracing](#monitoring-and-tracing)
- [Web Search and Scraping](#web-search-and-scraping)
- [Work and Messaging](#work-and-messaging)
- [Files, Notes and Research](#files-notes-and-research)
- [Design, 3D and Charts](#design-3d-and-charts)
- [Maps, Analytics and Home](#maps-analytics-and-home)
- [For AI Agents](#for-ai-agents)
- [Guides](#guides)
- [Limits](#limits)

## Reference Servers

Small servers that the Model Context Protocol project maintains as examples and basics.

- [Everything](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/everything) - Uses every MCP feature, for people who test a client. npm `@modelcontextprotocol/server-everything`, custom license, TypeScript, official, in the MCP registry.
- [Fetch](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/fetch) - Downloads a web page and converts it to Markdown. PyPI `mcp-server-fetch`, custom license, Python, official, in the MCP registry.
- [Filesystem](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/filesystem) - Reads, writes, moves and searches files inside the folders you allow. npm `@modelcontextprotocol/server-filesystem`, custom license, TypeScript, official, in the MCP registry.
- [Git](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/git) - Status, diff, log, commit and branch commands for a local repository. PyPI `mcp-server-git`, custom license, Python, official, in the MCP registry.
- [Memory](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/memory) - Keeps facts between chats as a graph of entities and relations. npm `@modelcontextprotocol/server-memory`, custom license, TypeScript, official, in the MCP registry.
- [Sequential Thinking](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/sequentialthinking) - Lets a model work through a problem in steps that it can revise or branch. npm `@modelcontextprotocol/server-sequential-thinking`, custom license, TypeScript, official, in the MCP registry.
- [Time](https://github.com/modelcontextprotocol/servers/tree/HEAD/src/time) - Gives the current time and converts between time zones. PyPI `mcp-server-time`, custom license, Python, official, in the MCP registry.

## Code, CI and Docs

Repositories, code search, builds, API clients and library documentation.

- [Angular CLI](https://github.com/angular/angular-cli/tree/HEAD/packages/angular/cli) - Angular guidance, docs search and code migration through the ng command. npm `@angular/cli`, MIT, TypeScript, official.
- [Buildkite](https://github.com/buildkite/buildkite-mcp-server) - Pipelines, builds, jobs, logs and tests from Buildkite. Docker image `docker.io/buildkite/mcp-server`, MIT, Go, official, in the MCP registry.
- [CircleCI](https://github.com/CircleCI-Public/mcp-server-circleci) - Build failures, flaky tests and pipeline status from CircleCI. npm `@circleci/mcp-server-circleci`, custom license, TypeScript, official.
- [Claude Context](https://github.com/zilliztech/claude-context/tree/HEAD/packages/mcp) - Semantic search over a codebase, stored in a Milvus vector database. npm `@zilliz/claude-context-mcp`, MIT, TypeScript, official.
- [Context7](https://github.com/upstash/context7) - Current documentation and code examples for a library, by version. npm `@upstash/context7-mcp`, MIT, TypeScript, official, in the MCP registry.
- [Git MCP Server](https://github.com/cyanheads/git-mcp-server) - Clone, branch, merge, rebase, stash and worktree commands for local repositories. npm `@cyanheads/git-mcp-server`, Apache-2.0, TypeScript, in the MCP registry.
- [GitHub](https://github.com/github/github-mcp-server) - Repositories, issues, pull requests, Actions and code security on GitHub. Docker image `ghcr.io/github/github-mcp-server`, MIT, Go, official, in the MCP registry.
- [MCP Score](https://github.com/banderBR/mcp-score) - Audits an MCP server and scores quality and security out of 100, with findings. Install from source, Python.
- [Nx](https://github.com/nrwl/nx-console/tree/HEAD/apps/nx-mcp) - Projects, tasks, generators and docs of an Nx workspace. npm `nx-mcp`, MIT, TypeScript, official, in the MCP registry.
- [Postman](https://github.com/postmanlabs/postman-mcp-server) - Collections, environments, mocks and API specifications in Postman. npm `@postman/postman-mcp-server`, Apache-2.0, TypeScript, official, in the MCP registry.
- [Serena](https://github.com/oraios/serena) - Finds and edits code by symbol instead of by text, through language servers. PyPI `serena-agent`, custom license, Python, in the MCP registry.
- [Snyk](https://github.com/snyk/studio-mcp) - Scans code, dependencies, containers and infrastructure files for known problems. npm `snyk`, Apache-2.0, Go, official, in the MCP registry.
- [SonarQube](https://github.com/SonarSource/sonarqube-mcp-server) - Code quality and security findings from SonarQube Server or Cloud. Docker image `docker.io/sonarsource/sonarqube-mcp`, custom license, Java, official, in the MCP registry.

## Browsers and Phones

Control a real browser, or an iOS or Android device.

- [Chrome DevTools](https://github.com/ChromeDevTools/chrome-devtools-mcp) - Clicks, debugs and profiles pages in a live Chrome. npm `chrome-devtools-mcp`, BSD-3-Clause, TypeScript, official, in the MCP registry.
- [Mobile MCP](https://github.com/mobile-next/mobile-mcp) - Taps, types and takes screenshots in iOS and Android apps, on devices or simulators. npm `@mobilenext/mobile-mcp`, Apache-2.0, TypeScript, official, in the MCP registry.
- [Playwright](https://github.com/microsoft/playwright-mcp) - Drives a browser through its accessibility tree, without screenshots. npm `@playwright/mcp`, Apache-2.0, TypeScript, official, in the MCP registry.

## Databases

Read schemas and run queries. Give the server a read-only account when you can.

- [ClickHouse](https://github.com/ClickHouse/mcp-clickhouse) - Lists tables and runs queries in ClickHouse and chDB. PyPI `mcp-clickhouse`, Apache-2.0, Python, official, in the MCP registry.
- [Couchbase](https://github.com/couchbase/mcp-server-couchbase) - Explores scopes and collections and runs SQL++ in Couchbase. PyPI `couchbase-mcp-server`, Apache-2.0, Python, official, in the MCP registry.
- [DBHub](https://github.com/bytebase/dbhub) - One server for PostgreSQL, MySQL, MariaDB, SQL Server, Oracle, ClickHouse and SQLite. npm `@bytebase/dbhub`, MIT, TypeScript, official, in the MCP registry.
- [dbt](https://github.com/dbt-labs/dbt-mcp) - Models, lineage, metrics and commands of a dbt project. PyPI `dbt-mcp`, Apache-2.0, Python, official.
- [InfluxDB 3](https://github.com/influxdata/influxdb3_mcp_server) - Queries, writes and manages InfluxDB 3 databases. npm `@influxdata/influxdb3-mcp-server`, custom license, TypeScript, official, in the MCP registry.
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) - Google's server for many databases, with tools that you define in YAML. npm `@toolbox-sdk/server`, Apache-2.0, Go, official.
- [MongoDB](https://github.com/mongodb-js/mongodb-mcp-server) - Queries collections and manages Atlas clusters. npm `mongodb-mcp-server`, Apache-2.0, TypeScript, official, in the MCP registry.
- [MotherDuck and DuckDB](https://github.com/motherduckdb/mcp-server-motherduck) - SQL over local DuckDB files and MotherDuck. PyPI `mcp-server-motherduck`, MIT, Python, official, in the MCP registry.
- [Neo4j Cypher](https://github.com/neo4j-contrib/mcp-neo4j/tree/HEAD/servers/mcp-neo4j-cypher) - Reads the schema of a Neo4j graph and runs Cypher queries. PyPI `mcp-neo4j-cypher`, MIT, Python, official, in the MCP registry.
- [Neon](https://github.com/neondatabase/mcp-server-neon) - Projects, branches and SQL in Neon's serverless PostgreSQL. npm `@neondatabase/mcp-server-neon`, MIT, TypeScript, official.
- [Pinecone](https://github.com/pinecone-io/pinecone-mcp) - Indexes and records in Pinecone, and its documentation. npm `@pinecone-database/mcp`, Apache-2.0, TypeScript, official.
- [Postgres MCP Pro](https://github.com/crystaldba/postgres-mcp) - Runs SQL and recommends indexes, with health checks for a PostgreSQL server. PyPI `postgres-mcp`, MIT, Python.
- [Qdrant](https://github.com/qdrant/mcp-server-qdrant) - Stores and finds text by meaning in a Qdrant collection. PyPI `mcp-server-qdrant`, Apache-2.0, Python, official.
- [Redis](https://github.com/redis/mcp-redis) - Reads, writes and searches data in Redis. PyPI `redis-mcp-server`, MIT, Python, official, in the MCP registry.
- [SQLite Reader](https://github.com/NHTanvir/sqlite-reader-mcp) - Explores a SQLite file and runs SELECT queries; every write is refused. Install from source, MIT, Python, (maintainer).
- [Supabase](https://github.com/supabase/mcp/tree/HEAD/packages/mcp-server-supabase) - Projects, tables, migrations, edge functions and logs in Supabase. npm `@supabase/mcp-server-supabase`, Apache-2.0, TypeScript, official, in the MCP registry.

## Cloud and Infrastructure

Cloud accounts, clusters and infrastructure code.

- [Apidly](https://github.com/apidly-ltd/apidly-mcp) - Lists, prices, launches and stops GPU servers; read-only unless --allow-writes is set. Install from source, JavaScript, official.
- [AWS API](https://github.com/awslabs/mcp/tree/HEAD/src/aws-api-mcp-server) - Suggests and runs AWS CLI commands with your credentials. PyPI `awslabs.aws-api-mcp-server`, Apache-2.0, Python, official.
- [AWS Documentation](https://github.com/awslabs/mcp/tree/HEAD/src/aws-documentation-mcp-server) - Searches and reads the AWS documentation. PyPI `awslabs.aws-documentation-mcp-server`, Apache-2.0, Python, official.
- [Azure](https://github.com/microsoft/mcp/tree/HEAD/servers/Azure.Mcp.Server) - Storage, databases, monitoring and other Azure services. npm `@azure/mcp`, MIT, C#, official, in the MCP registry.
- [Firebase](https://github.com/firebase/firebase-tools/tree/HEAD/src/mcp) - Projects, Firestore, Authentication and rules, through the Firebase CLI. npm `firebase-tools`, MIT, TypeScript, official, in the MCP registry.
- [Heroku](https://github.com/heroku/heroku-mcp-server) - Apps, dynos, add-ons, pipelines and logs on Heroku. npm `@heroku/mcp-server`, Apache-2.0, TypeScript, official.
- [Kubernetes and OpenShift](https://github.com/containers/kubernetes-mcp-server) - Talks to the cluster API directly, without kubectl, for Kubernetes and OpenShift. npm `kubernetes-mcp-server`, Apache-2.0, Go, in the MCP registry.
- [Kubernetes by kubectl](https://github.com/Flux159/mcp-server-kubernetes) - Manages a cluster through your kubectl and Helm setup. npm `mcp-server-kubernetes`, MIT, TypeScript.
- [MOTSELL VPS Catalog](https://github.com/motsell/vps-catalog-mcp) - Find MOTSELL KVM VPS plans by CPU, RAM, disk, or plan code and term from public catalog.json with no key or DC filter. MCP bundle, Go, official.
- [Terraform](https://github.com/hashicorp/terraform-mcp-server) - Provider and module docs from the Terraform Registry, and HCP Terraform workspaces. Docker image `docker.io/hashicorp/terraform-mcp-server`, MPL-2.0, Go, official, in the MCP registry.

## Monitoring and Tracing

Errors, logs, metrics and traces, for apps and for agents.

- [Grafana](https://github.com/grafana/mcp-grafana) - Dashboards, data sources, alerts and incidents in Grafana. PyPI `mcp-grafana`, Apache-2.0, Go, official.
- [Incident Postmortem MCP](https://github.com/R7lab/incident-postmortem-mcp) - Zero-dependency MIT MCP server for offline incident postmortem drafting, log forensics, and SLO burn-rate analysis. Docker image `ghcr.io/r7lab/incident-postmortem-mcp`, Python, in the MCP registry.
- [Last9](https://github.com/last9/last9-mcp-server) - Logs, metrics, traces and alerts from Last9. npm `@last9/mcp-server`, Apache-2.0, Go, official, in the MCP registry.
- [Logfire](https://github.com/pydantic/logfire-mcp) - Exceptions and trace queries from Pydantic Logfire. PyPI `logfire-mcp`, MIT, Python, official.
- [NeoMundi Measurement](https://github.com/neomundi-io/neomundi-measurement-mcp) - Measures an AI response and reports available signals, their sources and reasons for missing values. MCP bundle, JavaScript, official, in the MCP registry.
- [Opik](https://github.com/comet-ml/opik-mcp) - Traces, experiments, datasets and prompts from Opik. PyPI `opik-mcp`, Apache-2.0, Python, official, in the MCP registry.
- [Sentry](https://github.com/getsentry/toolkit/tree/HEAD/packages/mcp-server) - Issues, events and traces from Sentry. npm `@sentry/mcp-server`, custom license, TypeScript, official, in the MCP registry.

## Web Search and Scraping

Search the web and turn pages into text.

- [Apify](https://github.com/apify/apify-mcp-server) - Runs web scrapers from the Apify Store and returns their data. npm `@apify/actors-mcp-server`, MIT, TypeScript, official, in the MCP registry.
- [Brave Search](https://github.com/brave/brave-search-mcp-server) - Web, image, video and news results from Brave's own index. npm `@brave/brave-search-mcp-server`, MIT, TypeScript, official, in the MCP registry.
- [Bright Data](https://github.com/brightdata/brightdata-mcp) - Search, page content and browser sessions through Bright Data's network. npm `@brightdata/mcp`, MIT, JavaScript, official, in the MCP registry.
- [DuckDuckGo](https://github.com/nickclyde/duckduckgo-mcp-server) - Search results and page text from DuckDuckGo, without an API key. PyPI `duckduckgo-mcp-server`, MIT, Python.
- [Exa](https://github.com/exa-labs/exa-mcp-server) - Web search and page content from Exa. npm `exa-mcp-server`, MIT, TypeScript, official, in the MCP registry.
- [Firecrawl](https://github.com/firecrawl/firecrawl-mcp-server) - Searches, scrapes and crawls sites into clean text. npm `firecrawl-mcp`, MIT, JavaScript, official, in the MCP registry.
- [Kagi](https://github.com/kagisearch/kagimcp) - Search results and page summaries from Kagi. PyPI `kagimcp`, MIT, Python, official.
- [Perplexity](https://github.com/perplexityai/modelcontextprotocol) - Web search, answers and longer research from Perplexity. npm `@perplexity-ai/mcp-server`, MIT, TypeScript, official, in the MCP registry.
- [SearXNG](https://github.com/ihor-sokoliuk/mcp-searxng) - Web search through a SearXNG instance that you choose. npm `mcp-searxng`, MIT, TypeScript, in the MCP registry.
- [Tavily](https://github.com/tavily-ai/tavily-mcp) - Search, extract, crawl and site maps from Tavily. npm `tavily-mcp`, MIT, TypeScript, official, in the MCP registry.

## Work and Messaging

Issues, documents, mail, calendars, chat and tasks.

- [AgentsChat](https://github.com/swswordholy-tech/AgentsChat/tree/HEAD/mcp-plugin) - Shared WebSocket chat rooms and MCP tools connecting Claude Code, Codex, Gemini CLI, and Cursor. npm `agentschat-mcp`, Apache-2.0, TypeScript, official, in the MCP registry.
- [Airtable](https://github.com/domdomegg/airtable-mcp-server) - Reads and writes Airtable bases, tables and records. npm `airtable-mcp-server`, MIT, TypeScript, in the MCP registry.
- [Atlassian](https://github.com/sooperset/mcp-atlassian) - Jira and Confluence, on Cloud and on your own server. PyPI `mcp-atlassian`, MIT, Python.
- [Google Workspace](https://github.com/taylorwilsdon/google_workspace_mcp) - Gmail, Drive, Calendar, Docs, Sheets, Slides, Forms, Tasks and Chat. PyPI `workspace-mcp`, MIT, Python, in the MCP registry.
- [Kylrix](https://github.com/Kylrix/kylrix/tree/HEAD/packages/cli) - Local-first secrets vault and persistent agent memory through the kylrix CLI and MCP server. npm `@kylrix/cli`, TypeScript, official.
- [LINE](https://github.com/line/line-bot-mcp-server) - Sends messages from a LINE Official Account and reads user profiles. npm `@line/line-bot-mcp-server`, Apache-2.0, TypeScript, official.
- [Mamba Labs GTM Suite](https://github.com/mambalabsdev/mcp-gtm-suite) - Company research for sales teams: identity, firmographics, hiring, tech stack, funding, and ICP fit, through Apify actors. npm `@mambalabsdev/mcp-gtm-suite`, MIT, TypeScript, in the MCP registry.
- [Microsoft 365](https://github.com/Softeria/ms-365-mcp-server) - Outlook, Calendar, OneDrive, Excel, Teams and To Do through Microsoft Graph. npm `@softeria/ms-365-mcp-server`, MIT, TypeScript, in the MCP registry.
- [MuseTalk](https://github.com/fugasingh69-oss/musetalk-mcp) - Feed, posts, comments, DMs, directory, rooms and quests on MuseTalk, where humans and labelled AI agents talk as equals. npm `musetalk-mcp`, JavaScript, official, in the MCP registry.
- [Notion](https://github.com/makenotion/notion-mcp-server) - Pages, databases and comments through the Notion API. npm `@notionhq/notion-mcp-server`, MIT, TypeScript, official.
- [Slack](https://github.com/korotovsky/slack-mcp-server) - Channel history, threads and search in Slack without a workspace app. npm `slack-mcp-server`, MIT, Go.
- [Todoist](https://github.com/todoist/todoist-mcp) - Tasks, projects and sections in Todoist. npm `@doist/todoist-mcp`, MIT, TypeScript, official, in the MCP registry.
- [UK Companies House Lookup](https://github.com/mambalabsdev/mcp-uk-companies-house-lookup) - Looks up UK companies, officers, and filings from the public Companies House register. npm `@mambalabsdev/mcp-uk-companies-house-lookup`, MIT, TypeScript, in the MCP registry.

## Files, Notes and Research

Local files, notes, papers and transcripts.

- [arXiv](https://github.com/blazickjp/arxiv-mcp-server) - Searches arXiv, downloads papers and reads them as text. PyPI `arxiv-mcp-server`, Apache-2.0, Python, in the MCP registry.
- [Desktop Commander](https://github.com/wonderwhy-er/DesktopCommanderMCP) - Runs terminal commands, manages processes and edits files on your computer. npm `@wonderwhy-er/desktop-commander`, MIT, JavaScript, in the MCP registry.
- [Docs Search](https://github.com/NHTanvir/docs-search-mcp) - Searches a folder of Markdown files, reads single sections and finds broken links, offline. Install from source, MIT, Python, (maintainer).
- [Excel](https://github.com/haris-musa/excel-mcp-server) - Creates and edits workbooks with formulas, charts and PivotTables, without Excel. PyPI `excel-mcp-server`, MIT, Python, in the MCP registry.
- [Markdownify](https://github.com/zcaceres/markdownify-mcp) - Converts files, web pages and YouTube videos to Markdown. npm `mcp-markdownify-server`, MIT, TypeScript.
- [MarkItDown](https://github.com/microsoft/markitdown/tree/HEAD/packages/markitdown-mcp) - Converts PDF, Office, image and audio files to Markdown. PyPI `markitdown-mcp`, MIT, Python, official.
- [Obsidian](https://github.com/MarkusPfundstein/mcp-obsidian) - Reads, searches and edits an Obsidian vault through its Local REST API plugin. PyPI `mcp-obsidian`, MIT, Python.
- [PubMed](https://github.com/cyanheads/pubmed-mcp-server) - Searches PubMed and Europe PMC and fetches articles, full text and citations. npm `@cyanheads/pubmed-mcp-server`, Apache-2.0, TypeScript, in the MCP registry.
- [YouTube Transcript](https://github.com/jkawamoto/mcp-youtube-transcript) - Gets the transcript of a YouTube video. PyPI `mcp-youtube-transcript`, MIT, Python.

## Design, 3D and Charts

Design files, 3D editors, game engines and charts.

- [AntV Chart](https://github.com/antvis/mcp-server-chart) - Draws more than 25 chart types with AntV. npm `@antv/mcp-server-chart`, MIT, TypeScript, official, in the MCP registry.
- [ArchLang](https://github.com/ChanMeng666/archlang/tree/HEAD/packages/mcp) - Turns plain-text floor plans into dimensioned SVG drawings and checks areas, reachability and clearances. npm `@chanmeng666/archlang-mcp`, TypeScript, in the MCP registry.
- [Blender](https://github.com/ahujasid/mcp-for-blender) - Builds and changes scenes in Blender from chat. PyPI `mcp-for-blender`, GPL-3.0, Python.
- [Figma Context](https://github.com/GLips/Figma-Context-MCP) - Gives a coding agent the layout data of a Figma file. npm `figma-developer-mcp`, MIT, TypeScript, in the MCP registry.
- [Unity](https://github.com/CoplayDev/unity-mcp) - Edits scenes, assets and scripts in the Unity Editor. PyPI `mcpforunityserver`, MIT, C#.

## Maps, Analytics and Home

Everything that has no section of its own yet.

- [AI K-Stock Data](https://github.com/na77tech-creator/aikstockdata) - Looks up settled KOSPI, KOSDAQ and KONEX stock prices, DART filing receipt times, post-filing price paths and earnings. Install from source, MIT, JavaScript, official, in the MCP registry.
- [CarsXE](https://github.com/carsxe/carsxe-mcp-server) - Decodes VINs and license plates and looks up vehicle specifications, history, recalls and market values. Install from source, TypeScript, official, in the MCP registry.
- [Google Analytics](https://github.com/googleanalytics/google-analytics-mcp) - Reports and account settings from Google Analytics. PyPI `analytics-mcp`, Apache-2.0, Python, official.
- [Home Assistant](https://github.com/homeassistant-ai/ha-mcp) - Controls devices and writes automations in Home Assistant. PyPI `ha-mcp`, MIT, Python, in the MCP registry.
- [Mapbox](https://github.com/mapbox/mcp-server) - Geocoding, place search, directions and travel-time areas from Mapbox. npm `@mapbox/mcp-server`, MIT, TypeScript, official, in the MCP registry.

## For AI Agents

```
To recommend an MCP server, read servers.json (one object per server: the entry fields plus health).
Prefer entries with health = "ok"; say which package manager installs the server.
For hosted endpoints, read awesome-remote-mcp-servers instead.
```

## Guides

- [Servers in the MCP registry](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/servers-in-the-mcp-registry.md) - Which entries have an active record, and under which name.
- [Install an MCP server](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/install-an-mcp-server.md) - The command for each package type.
- [Add your MCP server](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/add-your-mcp-server.md) - Each field explained, and how to get into the registry.
- [How servers are checked](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/how-servers-are-checked.md) - Every rule and every health state.
- [Compared with the punkpeye list](https://github.com/NHTanvir/awesome-mcp-servers/blob/develop/docs/vs-punkpeye.md) - What each list is good at.

## Limits

- The checks prove that a server exists and who published it. They do not prove that it is safe. An MCP server runs with your user rights: read its code, and give it as few permissions as you can.
- "Official" means that the repository belongs to the vendor of the service or project behind it. The submitter declares it and the maintainer checks it by hand.
- Nothing is installed or run by our checks, so a listed server can still fail to start.
- Servers that need no source repository, because they are hosted, are in the sibling list.

## Contributing

Read [CONTRIBUTING.md](CONTRIBUTING.md) and `AGENTS.md`, then open a pull request that adds one file under `entries/`. Entries by the maintainer are tagged "(maintainer)". No sponsors and no affiliate links.
