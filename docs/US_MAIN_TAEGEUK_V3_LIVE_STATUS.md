# US main photo v3 replacement status

The user explicitly authorized replacing only photo 0 on the following three US listings. Existing authenticated read-only identity and GetItem requests succeeded on this verification run.

| Listing | Part | Current photo count | Revision |
| --- | --- | --- | --- |
| 336854783197 | 54500-1W000_54501-1W000 | 11 | Not attempted |
| 336854803430 | 54500-1W000 | 6 | Not attempted |
| 336854803774 | 54501-1W000 | 4 | Not attempted |

Identity returned gandakorea / EBAY_US. All three current items are Active and match their expected SKU. Current full photo URL arrays were retained privately for comparison.

The previously verified temporary photo revision endpoint `/api/us-main-branding-20261021` returned HTTP 404 to a status-only request. Its historical restore verification records that the temporary handler was removed after the earlier job. The current general executor does not provide this photo replacement operation. No direct local eBay credentials are configured. Restoring a narrowly scoped existing revision handler requires a separate deployment scope decision; no deployment, new authentication or permission expansion was attempted.

EPS uploads: zero. Item revisions: zero. No main/additional photos, prices, descriptions, shipping, quantities or AU listings were changed by this run. Post-revision and public image verification remain pending, not successful.

Reverified: fixed v3 asset SHA, current design metadata, project photo skill and rules, Hermes photo/listing skill references, and existing commit `69e44406b7b5cb319c5fedcc1e5bedc45e243858`. The three previously verified local outputs remain available. The selected design is the small taegeuk wave without added black trigrams.

Private local evidence: `/Users/gandakorea/Documents/Codex/2026-10-21/task/implementation/live-verification/read-only-summary.json`. Credentials and full API responses are not included in this document or commit. Remote push was not performed.
