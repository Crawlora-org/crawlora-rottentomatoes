import { RottenTomatoesClient } from "../src/index.js";

const client = new RottenTomatoesClient({ apiKey: "test-key" });
void client.editorialContent({"type": "article"});
void client.request("rottentomatoes-editorial-content", {"type": "article"});
const streamResponse: Promise<Response> = client.request("rottentomatoes-editorial-content", {"type": "article"}, { responseType: "stream" });
const operationStream: Promise<Response> = client.operation("rottentomatoes-editorial-content", {"type": "article"}, { responseType: "stream" });
const directStream: Promise<Response> = client.editorialContent({"type": "article"}, { responseType: "stream" });
void streamResponse; void operationStream; void directStream;
void client.request("rottentomatoes-editorial-content", {"type": "article", "query": "sample", "page": 1, "limit": 1, "taxonomy": "categories", "term_ids": "sample", "operator": "AND", "include_children": true}, { responseType: "text" });
const rawText: Promise<string> = client.request("rottentomatoes-editorial-content", {"type": "article"}, { responseType: "text" });
void rawText;


void client.browseFilters();
void client.request("rottentomatoes-browse-filters");
// @ts-expect-error The selected operation requires its documented params.
void client.editorialContent();
