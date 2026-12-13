// Node.js 18 or later
const response = await fetch(
  "https://api.fountly.dev/v1/public/streams/02152d5783dd44beac70a4d951be7e37/facts?heading=*",
  { signal: AbortSignal.timeout(20000) },
);
if (!response.ok) throw new Error(`HTTP ${response.status}`);
const stream = await response.json();
for (const heading of stream.headings) {
  for (const fact of heading.facts) {
    console.log(fact.statement, fact.writer_source_url, fact.fountly_url);
  }
}
