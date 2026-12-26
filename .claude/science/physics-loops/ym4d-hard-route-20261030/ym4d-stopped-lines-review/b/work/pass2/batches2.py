import io,os
B="(SSD)/Mac Storage/Work/Codex/ym4d/review-b/"
S="ym4d-exercise-1208/committee-snapshot/"
E="ym4d-exercise-1208/"
def files(*ps): return [p for p in ps]
bt={
"R28":("committee phases A to F: blind frameworks and syntheses of Claude and Codex members",
 [S+x for x in ["charter.txt","A-fable.md","A-opus.md","codex-A/A-codex.md","B-fable.md","B-opus.md","codex-B/B-codex.md","C-fable.md","C-opus.md","codex-C/C-codex.md","D-opus.md","codex-D/D-codex.md","F-opus/consensus.md","codex-F/consensus.md"]]),
"R29":("the same exercise by Google Carbon (twice), Grok, and the decisions of Google Neon; the dispatch log",
 [S+x for x in ["dispatch-queue.md","carbon-A/A-carbon.md","carbon/B-carbon.md","carbon/C-carbon.md","carbon2/A-carbon.md","carbon2/B-carbon.md","grok2/A-grok.md","grok2/B-grok.md","S-opus/screen-grok.md","codex-S/screen-grok.md","neon-od/recommendations.md","neon-od2/recommendations.md","neon-od3/recommendations.md"]]),
"R30":("committee phases G to L: reports of both members and their index files",
 [S+x for y in "GHIJKL" for x in ["%s-opus/report.md"%y,"%s-opus/index.md"%y,"codex-%s/report.md"%y,"codex-%s/index.md"%y]]),
"R31":("committee phases M to U: reports of both members and their index files",
 [S+x for y in "MNOPQRSTU" for x in ["%s-opus/report.md"%y,"%s-opus/index.md"%y,"codex-%s/report.md"%y,"codex-%s/index.md"%y]]),
"R32":("the exercise of 8 December (rows 2354 to 2357) and its checks",
 [E+x for x in ["BRIEF.md","CRUX_STATEMENTS.txt","REPORT.md","fable/EXERCISE.md","fable/SUMMARY.md","fable/APPROACH_REGISTRY.md","fable/CHECK.md","astra/EXERCISE.md","astra/SUMMARY.md","astra/APPROACH_REGISTRY.md","kill-astra/REPORT.md","kill-astra/NOTES.md"]]),
}
for k,(t,fs) in bt.items():
    n=0;c=0
    with io.open(B+"work/pass2/%s.list"%k,"w",encoding="utf-8") as f:
        f.write("# %s: %s\n# file (under record/) | lines | characters\n"%(k,t))
        for p in fs:
            q=B+"record/"+p
            if not os.path.exists(q): print("  missing",p); continue
            s=io.open(q,encoding="utf-8",errors="replace").read(); n+=1;c+=len(s)
            f.write("%s | %d | %d\n"%(p,s.count("\n"),len(s)))
    print(k,n,"files",c,"chars",t)
