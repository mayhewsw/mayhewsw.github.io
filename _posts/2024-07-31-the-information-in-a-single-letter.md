---
layout: post
title: Three letters, two letters, one letter?
excerpt: A completely useless blog post, just for fun. 
comments: true
tags: computers
---

If you're anything like me, you've spent considerable mental energy thinking about combinations of letters. I have a small brain, and can only concieve of finite, countable numbers of things, which is probably why I got into computer science. Combinations of letters form a nice, tidy, discrete space, and also somehow hold a tremendous amount of human meaning-making, which is probably why I got into Natural Language Processing.

I've written at least one [paper](https://aclanthology.org/D18-1345.pdf) that makes observations about how character sequences are discriminative of names vs non-names. I'll always be proud of coining the nonce words "abstractually" and "hoekstenberger", which you have never heard before, but instinctively know are "non-name" and "name", respectively. And yes, I know and love Borges' Library of Babel. If you have not read it, stop reading this silly blog and [go read that](https://maskofreason.wordpress.com/wp-content/uploads/2011/02/the-library-of-babel-by-jorge-luis-borges.pdf) instead. I even have another odd blog post [riffing on that subject](https://mayhewsw.github.io/2020/02/09/model-library-of-babel/).

But in this post, I wanted to ruminate on 1, 2, and 3 letter combinations, just for fun. Let's start with the boundaries. There are 26 possible sequences of length 1, 26^2 = 676 possible sequences of length 2, and 17,576 possible sequences of length 3. 

Here's a fun fact: an early standard for language name abbreviations, [ISO 639](https://en.wikipedia.org/wiki/ISO_639), used 2-letter abbreviations for languages, allowing up to 676 representations. But there are ~7000 languages in the world, so the standard eventually switched to using 3-letter combinations in a later version ([ISO 639-3](https://en.wikipedia.org/wiki/ISO_639-3)).

Among other things, this allowed internet trolls to publish jokes like this:

<blockquote class="twitter-tweet"><p lang="en" dir="ltr">Parents, are your teens secretly texting about languages using ISO-639-3 codes?? Learn the abbreviations below:<br><br>lol: Mongo<br>brb: Brao<br>smh: Samei<br>cya: Highland Chatino<br>btw: Butuanon<br>wtf: Watiwa<br>omg: Omagua</p>&mdash; Stephen Mayhew (@mayhewsw) <a href="https://twitter.com/mayhewsw/status/1144596241159819264?ref_src=twsrc%5Etfw">June 28, 2019</a></blockquote> <script async src="https://platform.twitter.com/widgets.js" charset="utf-8"></script>


So it's interesting that there are conflicts in the space of all 3-letter combinations, but I'm also fascinated by the breadth of possible meaning in this constrained space. First of all, there are a bunch of English words, including high-frequency stars like "the", "and", "for", and "but." 

In fact, here are some (furiously green?) sentences written using words of only 3 letters.

She ate the gum, but did not eat our pie. Our mom had the gun. Pay her! Per our map, she fed the hog one can, and put out six ads for Ben. 

Here's a bad poem made only of words with 3 letters:

How old was the cat?
Ten, but off the bat,
She will pay the fee
And let the cat see

I could go on.

There are a large number of _instantly recognizable_ organization names: CIA, FBI, IBM, WWE, BBC.


And amongst the remaining 3-letter combinations, consider the wide spanning cultural implications of the following:

- wtf
- heh
- xxx
- sex
- pot
- usa
- lol
- bmx
- ptl
- kms
- mrs
- iou
- sos

In the wrong context, some of these could get you fired, or at least get a strongly worded letter from HR.

Here's a poorly conceived and worded tweet that could conceivably get you fired:
wtf our dum ass ceo sux lol


## 2 Letter Combinations
All this to say: with 3 letters, you have a lot of information to work with. With 2 letters, the story is much different. 

There are some 2-letter words in English (it, as, an), and while they are frequent, they aren't the most frequent.  TODO: frequency stats

How about _instantly recognizable_ organization names? SI? The only terms I can think of are IT, PR, HR, which are all organizational sub-units local to a particular company. 

What about cultural implications of 2 letter combinations? They exist, but the implications aren't nearly as wide-ranging, or specific:
- fu
- ha
- pt
- hr
- mr
- ai
- ea
- pl
- en
- ex
 
For example, "pt" to a runner is "Physical Therapy" but to a machine learning person, it's "PyTorch." (Although both camps do training runs.)


Here's a sentence consisting only of 2 letter words:
"as it is an ox, we go to an ax, or we go as he is." 

The problem is the nouns. There just aren't that many two letter nouns.

I honestly don't think I could get fired for any tweet that consists only of 2 letter words. 


## 1 Letter Combinations

So far, I hope I've shown that as you reduce information in the name, you lose specificity. We've gone from "BBC" to "HR". We've gone from "CIA" to "AI".

How much less specificity is there in a single letter! There are exactly 2 words in English consisting of one letter ("A", and "I"), so no sentences or poems or tweets. 

I can think of some cases where a single letter refers to something locally, but it's always in conjunction with a definite article: "the L" (elevated train in Chicago), "the T" (light rail in Pittsburgh). It wouldn't work to say "I'm taking L downtown". But in other cases, the phrase is famously: "take the A-train."

James Bond has a character known by a single letter -- M -- but you would never understand the reference unless it is introduced in context with James Bond. There simply isn't enough information.

As you enumerate the list, no element holds specific meaning in the same way as in the space of 3-letter combinations. 

All this to say, any branding, or rebranding, of a company to use only a single letter is doomed to fail. This is not just because the majority of the users think the choice/chooser of the letter is dumb. Even if we all agreed on one particularly cool letter, and it was Mr. Rogers suggesting the rebranding, it wouldn't work. There just isn't enough information. You would always have to provide context. 


In Named Entity Recognition, we recognize names according to two signals: internal character-based signals of the word itself (see the "hoekstenberger" thing above) and external usage patterns. If I wrote: "Yesterday, I talked to ___ about the party, and she agreed to help." Assuming it is a single word, you would know that it is either a proper noun, or a pronoun in the blank. 

When you have zero internal information (as with X), you always have to rely on the context.

TODO: what about the argument that he wants "X" to become so iconic that everyone knows what it is? Feels like a pipedream.


how many words with vowels in them? Many are actual words 
4.7004 bits of entropy per character (log2 26)
5, 10, 14 bits

Cant do this with 2 chars
Or 1 char

And that’s why X will never catch on. There is no single letter that gives you enough bits to determine a usage. 

3d scatterplot showing usage frequency in some large ish corpus. Cool
How does this work? Do we use some bits to determine a category? 