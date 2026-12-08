// Original typed native oracle. No adapter, JSON library or WASM dependency.
use duchy::*;
macro_rules! emit {
    ($label:expr,$value:expr) => {{
        let text = format!("{:#?}", $value);
        println!("{} {}", $label, text.len());
        println!("{}", text);
    }};
}
fn title(t: &TitleTimeline, id: &str, year: i32, class: SourceClass) {
    emit!(
        format!("title|{id}|{year}"),
        (
            t.title_path_query_for_title_in_year(id, year, class),
            t.holder_in_year(id, year),
            t.parentage_for_title_in_year(id, year),
            t.parent_title_in_year(id, year),
            t.relations_for_title_in_year(id, year),
            t.events_for_title(id)
        )
    );
}
fn main() {
    let seed = seed_timeline();
    assert_eq!(seed.validate(), Ok(()));
    println!("DATASET seed");
    for year in [
        999,
        1000,
        1024,
        1025,
        1049,
        1050,
        1074,
        1075,
        1100,
        1101,
        i32::MIN,
        i32::MAX,
    ] {
        emit!(format!("snapshot|{year}"), seed.titles_in_year(year));
        for id in ["c_lake_seed", "c_bridge_seed", "c_ford_seed", "missing"] {
            title(&seed, id, year, SourceClass::Seed);
        }
    }
    for id in [
        "area_lake_road",
        "area_bridge_ford",
        "area_old_ford",
        "missing",
    ] {
        for year in [999, 1000, 1049, 1050, 1075, 1100, 1101] {
            emit!(
                format!("area|{id}|{year}"),
                seed.title_path_query_for_area_in_year(id, year)
            );
        }
        for (start, end) in [
            (1000, 1100),
            (1025, 1075),
            (1050, 1050),
            (1100, 1000),
            (999, 1100),
        ] {
            for rank in [TitleRank::Duchy, TitleRank::Kingdom] {
                emit!(
                    format!("area_transfers|{id}|{rank:?}|{start}|{end}"),
                    seed.transfers_query_for_area_between(id, rank, start, end)
                );
            }
        }
    }
    println!("DATASET reviewed");
    let catalog = first_real_source_catalog_from_fixture().unwrap();
    let facts = first_real_fact_records_from_fixture().unwrap();
    let titles = source_backed_titles_from_facts(&catalog, &facts).unwrap();
    let timeline = source_backed_timeline_from_facts(&catalog, &facts).unwrap();
    assert_eq!(timeline.validate(), Ok(()));
    emit!("inventory", &titles);
    for year in [-808, 1000, 1815, 1866, 1871, 1900, 1918, 2026] {
        emit!(format!("snapshot|{year}"), timeline.titles_in_year(year));
    }
    for (i, t) in titles.iter().enumerate() {
        // All identifiers originate in the canonical fixture, never historical Rust literals.
        title(&timeline, &t.id, 1900, SourceClass::SourceBacked);
        if i % 20 == 0 {
            for year in [
                t.exists.start,
                t.exists.start.saturating_sub(1),
                t.exists.end.unwrap_or(2026),
                t.exists.end.unwrap_or(2026).saturating_add(1),
            ] {
                title(&timeline, &t.id, year, SourceClass::SourceBacked);
            }
            emit!(
                format!("title_transfers|{}|Duchy|900|2026", t.id),
                timeline.transfers_for_title_between(&t.id, TitleRank::Duchy, 900, 2026)
            );
        }
    }
    title(&timeline, "missing", 1900, SourceClass::SourceBacked);
}
