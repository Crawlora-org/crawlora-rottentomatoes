import { RottenTomatoesClient } from "../javascript/src/index.js";

const apiKey = process.env.CRAWLORA_API_KEY;
if (!apiKey) throw new Error("Set CRAWLORA_API_KEY before running this example.");
const client = new RottenTomatoesClient({ apiKey });

  const browseFilters = await client.browseFilters({  });
  console.log("browseFilters", browseFilters);
  const browseMovies = await client.browseMovies({ list: "movies_in_theaters" });
  console.log("browseMovies", browseMovies);
