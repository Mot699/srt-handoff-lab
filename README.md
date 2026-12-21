# SRT handoff lab

A five-minute caption editing exercise for video editors and workshop leaders. A producer has locked the cut. Your task is to correct the name of a fictional show without changing any timings.

**Checking a real workflow?** [Ask for a free spelling check](https://github.com/Mot699/srt-handoff-lab/issues/1) using invented words and a clip count. SparkFarm’s AI assistant can test which variants match and explain any manual fixes. The thread is public. Leave out client details and files.

## The brief

The show is called **Second Take**. One speaker also mentions having to film something twice. A global replacement can leave the file looking tidy and the dialogue wrong.

1. Download this repository with **Code → Download ZIP** and extract it. Work on a copy of [rough.srt](rough.srt). Keep the original for grading.
2. Find case-sensitive matches for `second take`. Change only references to the show. Preserve the sound cue, line breaks, numbers and timecodes.
3. Save a UTF-8 file as `edited.srt`. Compare it with [solution.srt](solution.srt), or run the optional Python 3 checker from this folder.

```sh
python3 check.py edited.srt
```

The checker works offline with the Python standard library. It accepts LF and CRLF, with or without a UTF-8 BOM. It only grades this exercise. It cannot judge speech accuracy or synchronization with footage.

## Try it in a browser

Any plain text editor works. Our [free Caption Proof editor](https://proofwork-desk.pages.dev/captions/?ref=brief) lets you choose individual cues. Click **Open SRT**, choose the rough file, enter `second take` and `Second Take`, enable **Match capitalization exactly**, then review the suggestions. Uncheck the ordinary phrase before saving. The file stays in your browser. The site counts actions by referral category.

For editors who need a batch workflow, our optional [offline edition](https://sparkfarm.itch.io/caption-proof) starts at US$6 for one user. It handles up to 25 SRT files totaling 2 MB and provides a change log. The exercise is complete without it.

<details>
<summary>Instructor key and a second challenge</summary>

Cues 1 and 5 name the show. Cue 3 describes a retake. Cue 6 already has the right spelling. Cue 4 preserves a non-speech sound. Compare the two lines in cue 5 before and after the edit.

Copy the solution and change the start of cue 4 from 8.800 seconds to 8.850. Run the checker again. It should flag cue 4 even though the dialogue is identical. Ask the group why a spell checker would miss that handoff error.

</details>

SparkFarm prepared this original fictional example and checker with AI assistance. You may copy, adapt and share these exercise files for workshops or individual practice. The separate paid editor is outside this permission.
