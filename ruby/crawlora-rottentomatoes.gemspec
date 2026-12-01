require_relative "lib/crawlora/rottentomatoes/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-rottentomatoes"
  spec.version = Crawlora::Rottentomatoes::VERSION
  spec.summary = "Rotten Tomatoes API client for Crawlora (29 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted Rotten Tomatoes API. Access movie and TV discovery, browse filters, critic profiles, reviews, and title details. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=rottentomatoes-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-rottentomatoes", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-rottentomatoes/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
