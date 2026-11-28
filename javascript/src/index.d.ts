import type {
  CrawloraGeneratedGroups,
  OperationId,
  OperationParamsMap,
  OperationRequestArgs,
  OperationResponseMap
} from "./types.js";

export type CrawloraParams = Record<string, unknown>;
export type CrawloraLogEvent = { event: string; [key: string]: unknown };
export interface CrawloraRequestContext { operationId: string; method: string; url: string; headers: Record<string, string> }
export type CrawloraBeforeRequest = (ctx: CrawloraRequestContext) => void | Promise<void>;
export type CrawloraAfterResponse = (operationId: string, status: number, headers: Record<string, string>, body: unknown) => unknown;

export interface CrawloraClientOptions {
  apiKey?: string;
  jwtToken?: string;
  baseUrl?: string;
  timeout?: number;
  retries?: number;
  retryDelay?: number;
  maxRetryDelay?: number;
  retryStatuses?: Iterable<number>;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
  onRetry?: (attempt: number, error: CrawloraError, delay: number) => void;
  requestId?: boolean;
  idempotencyKeys?: boolean;
  rateLimit?: number;
  maxConcurrency?: number;
  logger?: (event: CrawloraLogEvent) => void;
  beforeRequest?: CrawloraBeforeRequest | Iterable<CrawloraBeforeRequest>;
  afterResponse?: CrawloraAfterResponse | Iterable<CrawloraAfterResponse>;
  headers?: Record<string, string>;
  userAgent?: string | false;
  fetch?: typeof globalThis.fetch;
}

export interface CrawloraRequestOptions {
  headers?: Record<string, string>;
  responseType?: "auto" | "json" | "text" | "stream";
  timeout?: number;
  signal?: AbortSignal;
  retries?: number;
  isRetryable?: (status: number, error: CrawloraError) => boolean;
}

export interface OperationDefinition {
  id: string; method: string; path: string; pathParams: string[];
  queryParams: Array<{ name: string; in?: "query"; collectionFormat?: string; type?: string; required?: boolean; enum?: string[] }>;
  formParams: Array<{ name: string; in?: "formData"; type?: string; required?: boolean; enum?: string[] }>;
  bodyParam?: string; bodyRequired?: boolean; consumes: string[]; produces: string[]; security: string[];
  paginatable?: boolean; cursorParams?: string[];
}

export class CrawloraError extends Error {
  status: number; code?: number; body: unknown; headers: Record<string, string>;
  response?: Response; cause?: unknown; retryable?: boolean; requestId?: string;
}
export class CrawloraClientError extends CrawloraError {}
export class CrawloraServerError extends CrawloraError {}
export class CrawloraNetworkError extends CrawloraError {}

export interface CrawloraPaginateOptions extends CrawloraRequestOptions {
  pageParam?: string; cursorParam?: string; nextCursor?: (page: unknown) => unknown;
  start?: unknown; step?: number; maxPages?: number;
}
export interface CrawloraPaginateItemsOptions extends CrawloraPaginateOptions {
  items?: (page: unknown) => Iterable<unknown>;
}

export class CrawloraClient {
  constructor(options?: CrawloraClientOptions);
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  paginate<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateOptions): AsyncGenerator<OperationResponseMap[I], void, unknown>;
  paginateItems<I extends OperationId>(operationId: I, params?: OperationParamsMap[I], options?: CrawloraPaginateItemsOptions): AsyncGenerator<unknown, void, unknown>;
  [group: string]: unknown;
}
export interface CrawloraClient extends CrawloraGeneratedGroups {}

export class RottenTomatoesClient extends CrawloraClient {
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browseFilters(params?: OperationParamsMap["rottentomatoes-browse-filters"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browseMovies(params?: OperationParamsMap["rottentomatoes-browse-movies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  browseTv(params?: OperationParamsMap["rottentomatoes-browse-tv"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  critic(params?: OperationParamsMap["rottentomatoes-critic"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  criticPublications(params?: OperationParamsMap["rottentomatoes-critic-publications"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  criticReviews(params?: OperationParamsMap["rottentomatoes-critic-reviews"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  criticsAuthors(params?: OperationParamsMap["rottentomatoes-critics-authors"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialContent(params: OperationParamsMap["rottentomatoes-editorial-content"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialDetail(params: OperationParamsMap["rottentomatoes-editorial-detail"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialSearch(params: OperationParamsMap["rottentomatoes-editorial-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialSection(params: OperationParamsMap["rottentomatoes-editorial-section"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialTaxonomies(params?: OperationParamsMap["rottentomatoes-editorial-taxonomies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialTerms(params: OperationParamsMap["rottentomatoes-editorial-terms"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  editorialTypes(params?: OperationParamsMap["rottentomatoes-editorial-types"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episode(params?: OperationParamsMap["rottentomatoes-episode"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  episodeReviews(params?: OperationParamsMap["rottentomatoes-episode-reviews"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movie(params?: OperationParamsMap["rottentomatoes-movie"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movieReviews(params?: OperationParamsMap["rottentomatoes-movie-reviews"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movieVideos(params?: OperationParamsMap["rottentomatoes-movie-videos"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  movies(params?: OperationParamsMap["rottentomatoes-movies"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  person(params?: OperationParamsMap["rottentomatoes-person"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publication(params: OperationParamsMap["rottentomatoes-publication"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  publicationReviews(params: OperationParamsMap["rottentomatoes-publication-reviews"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  search(params: OperationParamsMap["rottentomatoes-search"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  season(params?: OperationParamsMap["rottentomatoes-season"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  seasonReviews(params?: OperationParamsMap["rottentomatoes-season-reviews"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  series(params?: OperationParamsMap["rottentomatoes-series"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemapUrls(params: OperationParamsMap["rottentomatoes-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  sitemaps(params?: OperationParamsMap["rottentomatoes-sitemaps"], options?: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browseFilters(params?: OperationParamsMap["rottentomatoes-browse-filters"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browseMovies(params?: OperationParamsMap["rottentomatoes-browse-movies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  browseTv(params?: OperationParamsMap["rottentomatoes-browse-tv"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  critic(params?: OperationParamsMap["rottentomatoes-critic"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  criticPublications(params?: OperationParamsMap["rottentomatoes-critic-publications"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  criticReviews(params?: OperationParamsMap["rottentomatoes-critic-reviews"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  criticsAuthors(params?: OperationParamsMap["rottentomatoes-critics-authors"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialContent(params: OperationParamsMap["rottentomatoes-editorial-content"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialDetail(params: OperationParamsMap["rottentomatoes-editorial-detail"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialSearch(params: OperationParamsMap["rottentomatoes-editorial-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialSection(params: OperationParamsMap["rottentomatoes-editorial-section"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialTaxonomies(params?: OperationParamsMap["rottentomatoes-editorial-taxonomies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialTerms(params: OperationParamsMap["rottentomatoes-editorial-terms"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  editorialTypes(params?: OperationParamsMap["rottentomatoes-editorial-types"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episode(params?: OperationParamsMap["rottentomatoes-episode"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  episodeReviews(params?: OperationParamsMap["rottentomatoes-episode-reviews"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movie(params?: OperationParamsMap["rottentomatoes-movie"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movieReviews(params?: OperationParamsMap["rottentomatoes-movie-reviews"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movieVideos(params?: OperationParamsMap["rottentomatoes-movie-videos"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  movies(params?: OperationParamsMap["rottentomatoes-movies"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  person(params?: OperationParamsMap["rottentomatoes-person"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publication(params: OperationParamsMap["rottentomatoes-publication"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  publicationReviews(params: OperationParamsMap["rottentomatoes-publication-reviews"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  search(params: OperationParamsMap["rottentomatoes-search"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  season(params?: OperationParamsMap["rottentomatoes-season"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  seasonReviews(params?: OperationParamsMap["rottentomatoes-season-reviews"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  series(params?: OperationParamsMap["rottentomatoes-series"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemapUrls(params: OperationParamsMap["rottentomatoes-sitemap-urls"], options: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;
  sitemaps(params?: OperationParamsMap["rottentomatoes-sitemaps"], options?: CrawloraRequestOptions & { responseType: "text" }): Promise<string>;

  request<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  request<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  operation<I extends OperationId>(operationId: I, params: OperationParamsMap[I], options: CrawloraRequestOptions & { responseType: "stream" }): Promise<Response>;
  operation<I extends OperationId>(operationId: I, ...args: OperationRequestArgs<I>): Promise<OperationResponseMap[I]>;
  browseFilters(...args: OperationRequestArgs<"rottentomatoes-browse-filters">): Promise<OperationResponseMap["rottentomatoes-browse-filters"]>;
  browseMovies(...args: OperationRequestArgs<"rottentomatoes-browse-movies">): Promise<OperationResponseMap["rottentomatoes-browse-movies"]>;
  browseTv(...args: OperationRequestArgs<"rottentomatoes-browse-tv">): Promise<OperationResponseMap["rottentomatoes-browse-tv"]>;
  critic(...args: OperationRequestArgs<"rottentomatoes-critic">): Promise<OperationResponseMap["rottentomatoes-critic"]>;
  criticPublications(...args: OperationRequestArgs<"rottentomatoes-critic-publications">): Promise<OperationResponseMap["rottentomatoes-critic-publications"]>;
  criticReviews(...args: OperationRequestArgs<"rottentomatoes-critic-reviews">): Promise<OperationResponseMap["rottentomatoes-critic-reviews"]>;
  criticsAuthors(...args: OperationRequestArgs<"rottentomatoes-critics-authors">): Promise<OperationResponseMap["rottentomatoes-critics-authors"]>;
  editorialContent(...args: OperationRequestArgs<"rottentomatoes-editorial-content">): Promise<OperationResponseMap["rottentomatoes-editorial-content"]>;
  editorialDetail(...args: OperationRequestArgs<"rottentomatoes-editorial-detail">): Promise<OperationResponseMap["rottentomatoes-editorial-detail"]>;
  editorialSearch(...args: OperationRequestArgs<"rottentomatoes-editorial-search">): Promise<OperationResponseMap["rottentomatoes-editorial-search"]>;
  editorialSection(...args: OperationRequestArgs<"rottentomatoes-editorial-section">): Promise<OperationResponseMap["rottentomatoes-editorial-section"]>;
  editorialTaxonomies(...args: OperationRequestArgs<"rottentomatoes-editorial-taxonomies">): Promise<OperationResponseMap["rottentomatoes-editorial-taxonomies"]>;
  editorialTerms(...args: OperationRequestArgs<"rottentomatoes-editorial-terms">): Promise<OperationResponseMap["rottentomatoes-editorial-terms"]>;
  editorialTypes(...args: OperationRequestArgs<"rottentomatoes-editorial-types">): Promise<OperationResponseMap["rottentomatoes-editorial-types"]>;
  episode(...args: OperationRequestArgs<"rottentomatoes-episode">): Promise<OperationResponseMap["rottentomatoes-episode"]>;
  episodeReviews(...args: OperationRequestArgs<"rottentomatoes-episode-reviews">): Promise<OperationResponseMap["rottentomatoes-episode-reviews"]>;
  movie(...args: OperationRequestArgs<"rottentomatoes-movie">): Promise<OperationResponseMap["rottentomatoes-movie"]>;
  movieReviews(...args: OperationRequestArgs<"rottentomatoes-movie-reviews">): Promise<OperationResponseMap["rottentomatoes-movie-reviews"]>;
  movieVideos(...args: OperationRequestArgs<"rottentomatoes-movie-videos">): Promise<OperationResponseMap["rottentomatoes-movie-videos"]>;
  movies(...args: OperationRequestArgs<"rottentomatoes-movies">): Promise<OperationResponseMap["rottentomatoes-movies"]>;
  person(...args: OperationRequestArgs<"rottentomatoes-person">): Promise<OperationResponseMap["rottentomatoes-person"]>;
  publication(...args: OperationRequestArgs<"rottentomatoes-publication">): Promise<OperationResponseMap["rottentomatoes-publication"]>;
  publicationReviews(...args: OperationRequestArgs<"rottentomatoes-publication-reviews">): Promise<OperationResponseMap["rottentomatoes-publication-reviews"]>;
  search(...args: OperationRequestArgs<"rottentomatoes-search">): Promise<OperationResponseMap["rottentomatoes-search"]>;
  season(...args: OperationRequestArgs<"rottentomatoes-season">): Promise<OperationResponseMap["rottentomatoes-season"]>;
  seasonReviews(...args: OperationRequestArgs<"rottentomatoes-season-reviews">): Promise<OperationResponseMap["rottentomatoes-season-reviews"]>;
  series(...args: OperationRequestArgs<"rottentomatoes-series">): Promise<OperationResponseMap["rottentomatoes-series"]>;
  sitemapUrls(...args: OperationRequestArgs<"rottentomatoes-sitemap-urls">): Promise<OperationResponseMap["rottentomatoes-sitemap-urls"]>;
  sitemaps(...args: OperationRequestArgs<"rottentomatoes-sitemaps">): Promise<OperationResponseMap["rottentomatoes-sitemaps"]>;
}
export { RottenTomatoesClient as Client };
export const operations: Record<string, OperationDefinition>;
export const groups: Record<string, Record<string, string>>;
export const operationCount: number;
export const OperationIds: Readonly<Record<string, OperationId>>;
export const VERSION: string;
export * from "./types.js";
export default RottenTomatoesClient;
