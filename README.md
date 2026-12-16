# Gabriel Tang

Computer Science & Business student at NUS. I build small products end to end and ship them: an iOS app on the App Store, a live air-quality bot for Singapore, and tools that turn public data feeds into something people can use.

📍 Singapore · [LinkedIn](https://www.linkedin.com/in/gabriel-tang-203389268)

## Currently building: [HELB](https://www.helbapp.com)

HELB (Help Buy) connects shoppers in Singapore with travellers who can bring back things sold only overseas, from Japanese snacks to Korean skincare and limited-run merch. Shoppers post a request, a traveller heading there takes it on, and HELB holds the payment until both sides confirm the hand-over. It runs as a Telegram mini-app with a mobile app on the way, has about 5,000 users, and is backed by NUS and BLOCK71.

**Stack:** TypeScript, React Native (Expo), Express, Supabase (Postgres), Telegram Mini Apps\
[helbapp.com](https://www.helbapp.com) · [Try it on Telegram](https://t.me/helbapp_bot)

## Things I've built

### Worked: workout planner on the App Store
A native iOS app for planning workouts ahead of time and logging them as you train. Designed, built and published to the App Store.

**Stack:** Swift, SwiftUI\
[App Store](https://apps.apple.com/sg/app/worked/id6747326259) · [Code](https://github.com/gabrieltang515/Worked)

### Hazey: live air-quality dashboard and Telegram bot for Singapore
Pulls NEA's PSI and PM2.5 readings from data.gov.sg every five minutes, keeps the history in a database, and shows each region on a map with 24-hour trends. A Telegram channel posts scheduled reports and sends an alert as soon as PSI goes above 200. When NEA's feed goes down, the site keeps showing the last good reading and labels it as delayed.

**Stack:** JavaScript, Cloudflare Workers, D1 (SQLite), Telegram Bot API\
[Live dashboard](https://hazey.gabrieltang515.workers.dev) · [@hazey_sg on Telegram](https://t.me/hazey_sg) · [Code](https://github.com/gabrieltang515/hazey)

### ParkPulse: see free HDB carpark lots before you drive
A mobile app that shows live lot availability for HDB carparks on a map. A backend service polls LTA DataMall every minute, stores readings in Postgres with PostGIS for location queries, and serves them to the app. Includes place search, stale-data warnings, a nightly data rollup, and integration tests against a real Postgres database.

**Stack:** TypeScript, React Native (Expo), Node.js, Postgres + PostGIS, Docker\
[Code](https://github.com/gabrieltang515/ParkPulse)

### Recipier: ask for recipes in plain English
Type "what can I make with spinach and chicken?" and get recipes with steps, substitutions and allergen alerts. Recipes come from a custom crawler that respects robots.txt, search combines vector and keyword matching, and GPT-4o-mini writes the answers from the retrieved recipes.

**Stack:** Python, ChromaDB, BM25, OpenAI API, Streamlit\
[Live app](https://recipier.streamlit.app) · [Code](https://github.com/Recipier1/Recipier)

## Also

- **[Review quality detection](https://github.com/gabrieltang515/tiktoktechjam)** (TikTok TechJam): an ensemble of Random Forest and XGBoost that flags spam, ads and off-topic restaurant reviews and routes borderline cases to human review.
- **[Kalshi markets dashboard](https://github.com/gabrieltang515/kalshidashboard)**: a Streamlit app showing the top prediction markets in economics, crypto and politics, with implied probability and 24-hour volume.

## Tools

- **Languages:** Python, TypeScript, JavaScript, Swift, Java, SQL
- **Backend and data:** Node.js, Express, Supabase, Postgres / PostGIS, Cloudflare Workers, Docker
- **ML:** XGBoost, scikit-learn, pandas
- **Apps:** SwiftUI, React Native (Expo), Streamlit
