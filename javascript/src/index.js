import { groups } from "./operations.js";
import {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
} from "./client.js";

export class RottenTomatoesClient extends CrawloraClient {
  constructor(options = {}) {
    super({ ...options, userAgent: options.userAgent ?? "crawlora-rottentomatoes-js/0.1.0" });
    this["browseFilters"] = (...args) => this.request("rottentomatoes-browse-filters", ...args);
    this["browseMovies"] = (...args) => this.request("rottentomatoes-browse-movies", ...args);
    this["browseTv"] = (...args) => this.request("rottentomatoes-browse-tv", ...args);
    this["critic"] = (...args) => this.request("rottentomatoes-critic", ...args);
    this["criticPublications"] = (...args) => this.request("rottentomatoes-critic-publications", ...args);
    this["criticReviews"] = (...args) => this.request("rottentomatoes-critic-reviews", ...args);
    this["criticsAuthors"] = (...args) => this.request("rottentomatoes-critics-authors", ...args);
    this["editorialContent"] = (...args) => this.request("rottentomatoes-editorial-content", ...args);
    this["editorialDetail"] = (...args) => this.request("rottentomatoes-editorial-detail", ...args);
    this["editorialSearch"] = (...args) => this.request("rottentomatoes-editorial-search", ...args);
    this["editorialSection"] = (...args) => this.request("rottentomatoes-editorial-section", ...args);
    this["editorialTaxonomies"] = (...args) => this.request("rottentomatoes-editorial-taxonomies", ...args);
    this["editorialTerms"] = (...args) => this.request("rottentomatoes-editorial-terms", ...args);
    this["editorialTypes"] = (...args) => this.request("rottentomatoes-editorial-types", ...args);
    this["episode"] = (...args) => this.request("rottentomatoes-episode", ...args);
    this["episodeReviews"] = (...args) => this.request("rottentomatoes-episode-reviews", ...args);
    this["movie"] = (...args) => this.request("rottentomatoes-movie", ...args);
    this["movieReviews"] = (...args) => this.request("rottentomatoes-movie-reviews", ...args);
    this["movieVideos"] = (...args) => this.request("rottentomatoes-movie-videos", ...args);
    this["movies"] = (...args) => this.request("rottentomatoes-movies", ...args);
    this["person"] = (...args) => this.request("rottentomatoes-person", ...args);
    this["publication"] = (...args) => this.request("rottentomatoes-publication", ...args);
    this["publicationReviews"] = (...args) => this.request("rottentomatoes-publication-reviews", ...args);
    this["search"] = (...args) => this.request("rottentomatoes-search", ...args);
    this["season"] = (...args) => this.request("rottentomatoes-season", ...args);
    this["seasonReviews"] = (...args) => this.request("rottentomatoes-season-reviews", ...args);
    this["series"] = (...args) => this.request("rottentomatoes-series", ...args);
    this["sitemapUrls"] = (...args) => this.request("rottentomatoes-sitemap-urls", ...args);
    this["sitemaps"] = (...args) => this.request("rottentomatoes-sitemaps", ...args);
  }
}

export { RottenTomatoesClient as Client };
export {
  CrawloraClient,
  CrawloraClientError,
  CrawloraError,
  CrawloraNetworkError,
  CrawloraServerError
};
export { groups, operations, operationCount, OperationIds } from "./operations.js";
export const VERSION = "0.1.0";
export default RottenTomatoesClient;
