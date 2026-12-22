# Primary-source register

Checked 2026-12-22. Sources below are research/publication or official data-host pages; GitHub is not used as a source of dataset facts.

1. **arXiv paper record (first-submission date and DOI):** https://arxiv.org/abs/2611.40310  
   v1 first submitted 2026-11-30 UTC; DOI 10.48550/arXiv.2611.40310.
2. **arXiv full text:** https://arxiv.org/html/2611.40310v1  
   Key sections: §5.1 distinguishes internal 15,952-hour training collection from public 5,025-hour artifact; §5.3 describes public corpus and complete-chain coverage; §6 describes π0.5 CPT and real-robot validation.
3. **Author/institution research page:** https://research.airoa.io/publications/moma/  
   Summarizes 80,000+ recorded hours, 56 robots/eight sites, public 5,025-hour release, and 85.7% PA-level success.
4. **Official Hugging Face dataset card:** https://huggingface.co/datasets/airoa-org/airoa-moma-5k  
   Current card identifies 1,184,259 episodes, 180,905,084 frames, 5,025.1 h, 44 robots/five sites, LeRobot v3.0, train-only split and custom AIRoA terms.
5. **Official companion storage bucket:** https://huggingface.co/buckets/airoa-org/airoa-moma-5k  
   Exposes the v2.1 per-episode layout and Japanese license file; do not confuse its format with the v3.0 packed dataset card.
6. **Official released policy checkpoint:** https://huggingface.co/airoa-org/airoa-pi05-hsr-base  
   Checkpoint associated with the internal CPT training collection; not a checkpoint trained on the public 5k release alone.
7. **Official rebake software page:** https://github.com/airoa-org/rebake  
   Paper identifies this converter as Apache-2.0; cited only for software provenance, not as evidence for dataset facts.

## Provenance note
The public dataset is a curated later release from the same 75-task / 93-template family as the internal CPT training collection, but the paper explicitly separates them. All size and experiment figures above are kept in their respective scopes. No dataset payload was fetched; no local checksum is claimed.
