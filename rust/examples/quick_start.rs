use crawlora_rottentomatoes::{
    Client, ModelRottentomatoesBrowseFiltersResponseDoc, RottentomatoesBrowseFiltersParams,
};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .rottentomatoes
        .browse_filters(RottentomatoesBrowseFiltersParams {
            ..Default::default()
        })
        .await?;
    let data: ModelRottentomatoesBrowseFiltersResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
