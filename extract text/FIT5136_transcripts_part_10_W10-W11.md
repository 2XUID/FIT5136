# FIT5136 Transcripts Extract - Part 10 of 10

- Category: `transcripts`
- Week range: Week 10 to Week 11
- Token count (`o200k_base`): 22260
- Scope: Week1-Week11 local course files; `Assignment` excluded
- Output file: `FIT5136_transcripts_part_10_W10-W11.md`
- Extraction note: body text is copied/extracted from the listed local files; Markdown headings were added only for source, page, and chunk navigation.

## Sources Covered In This Part

- `Week10\Week 10 - White-box Testing, CICD, Code Review.txt`
- `Week11\Week 11 - Software Engineering Ethics.txt`

---

## Week 10 | Transcripts

**Source:** `Week10\Week 10 - White-box Testing, CICD, Code Review.txt`

**Unit:** Transcript chunk 16 of 17

76:25 example why a reviewer need to review
76:28 

76:28 like just one single lines of code
76:29 

76:29 change here. So that means the the
76:31 

76:31 change should be much more uh purposeful
76:34 

76:34 should be more meaningful that kind of
76:35 

76:35 thing and as a reviewer you should not
76:38 

76:38 you should not give like a critics like
76:40 

76:40 in a way too nitpicking too details
76:42 

76:42 right oh yeah missing space here okay it
76:45 

76:45 doesn't make any sense right okay
76:47 

76:47 because the goal of the uh modern code
76:51 

76:51 review is to uh serve as a quality gate
76:55 

76:55 before you ship the software to the
76:57 

76:57 customer okay the goal is not about Who
76:60 

76:60 is the best uh uh buck fighter? No.
77:02 

77:02 Okay. It's about the team collaboration.
77:05 

77:05 It's about the uh uh the uh ensure that
77:09 

77:09 the code that is cheap has someone has
77:11 

77:11 an owner and someone take
77:13 

77:13 responsibility. Okay.
77:16 

77:16 Okay. And as a team, as an organization,
77:18 

77:18 I think we we need to skip. Okay. So, an
77:20 

77:20 examples of the code review policy.
77:22 

77:22 Let's say you you set up a GitLab uh
77:25 

77:25 report, right? What uh one thing that
77:28 

77:28 you need to uh define is that uh how
77:31 

77:31 many reviewers that you need per pull
77:33 

77:33 request and who should review the code,
77:36 

77:36 how large of the code, how often it is
77:39 

77:39 uh that uh you should commit that kind
77:41 

77:41 of thing, you know, or or create a pull
77:43 

77:43 request uh and when should be reviewed.
77:46 

77:46 That's like a policy, general policy.
77:48 

77:48 Okay? And how soon a reviewer should
77:50 

77:50 respond, right? when uh as a reviewer
77:53 

77:53 when you want to review the code. Okay.
77:57 

77:57 So you should not just look at the code
77:59 

77:59 but you should look at the design you
78:01 

78:01 know whether the code is well designed
78:03 

78:03 or not appropriate for your system or
78:05 

78:05 not whether the functionality uh is
78:08 

78:08 correct or not whether the code is way
78:10 

78:10 too complex or not right or whether the
78:13 

78:13 variable naming is uh make any sense
78:16 

78:16 okay it's not just like in a b c d until
78:19 

78:19 c something like that it doesn't like no
78:22 

78:22 one really understand okay um so however
78:26 

78:26 there's a Uh there are some kites as
78:28 

78:28 well. Um uh uh sometimes u developers
78:33 

78:33 might have uh their own ego. You know a
78:35 

78:35 code review it means that someone is uh
78:39 

78:39 uh looking over your work right uh and
78:42 

78:42 then you might have uh some attachment
78:44 

78:44 to it. So sometimes it's a bit hard to
78:46 

78:46 take the criticism. But one thing that I
78:49 

78:49 really want to mention is that you
78:52 

78:52 should acknowledge the criticism and
78:54 

78:54 then move on. Right? uh and the uh the
78:57 

78:57 criticism or the feedback is only for
78:60 

78:60 the code not the personal uh uh or or
79:03 

79:03 yourself at all. The goal is just only
79:05 

79:05 to improve the code. Okay.
79:08 

79:08 Uh yeah. So there are some principles
79:10 

79:10 here. Code review p request should be
79:12 

79:12 start of a conversation not the end.
79:14 

79:14 Right? A great code review is a great
79:16 

79:16 software engineer because being able to
79:18 

79:18 dig in and understand someone else code
79:21 

79:21 and you can actually suggest how to
79:23 

79:23 improve it. That's the good thing. Okay.
79:25 

79:25 Very fantastic. All right. Uh don't
79:28 

79:28 assume that something uh it is obvious.
79:30 

79:30 Oh, I I expect that you should do this.
79:33 

79:33 Why you don't know it? Okay. That's not
79:35 

79:35 nice at all. Oh, you should provide a
79:37 

79:37 more concrete and actionable suggestion,
79:40 

79:40 right? That okay. Oh, why don't you try
79:42 

79:42 this? Uh what about this? What about
79:43 

79:43 that? Right. Okay. This is uh an
79:46 

79:46 examples of the informative pull
79:48 

79:48 request. Okay. um you uh highlight uh
79:52 

79:52 the the what is that the purpose of the
79:55 

79:55 uh pull request and you uh the very
79:58 

79:58 first sentence also give you the goal
79:60 

79:60 right away uh what what is the purpose
80:02 

80:02 of this po PR and why uh this uh PR is
80:06 

80:06 important that kind of thing okay so it
80:08 

80:08 should be detailed enough so that uh the
80:11 

80:11 team understand what is the purpose of
80:13 

80:13 this uh PR okay
80:16 

80:16 so a good code review uh summary should
80:20 

80:20 include the background context. Uh what
80:22 

80:22 the bug or the feature is uh what the
80:25 

80:25 change achieves, how the change is
80:27 

80:27 tested. You uh it should describe the no
80:30 

80:30 limitation or anything that is missing.
80:33 

80:33 Uh that config. Okay. Uh yeah. Okay,
80:38 

80:38 that's it. Okay, that's all for today.
80:40 

80:40 Uh if you have any questions um uh
80:44 

80:44 please feel free to ask me on ED. And
80:46 

80:46 don't forget about the the book. Okay.
80:48 

80:48 Uh something that I really want to
80:50 

80:50 emphasize, I publish uh a new book here.
80:53 

80:53 Uh this is uh still in an early phase.
80:56 

80:56 All right. I really want to take
80:58 


## Week 10 | Transcripts

**Source:** `Week10\Week 10 - White-box Testing, CICD, Code Review.txt`

**Unit:** Transcript chunk 17 of 17

80:58 feedback if next semester we apply this
81:01 

81:01 book as a learning resources. What do
81:03 

81:03 you think about that? Uh is it too easy?
81:06 

81:06 Is it too difficult? Uh which part that
81:08 

81:08 is unclear? Yeah, I am more than happy
81:11 

81:11 to take any feedback and the suggestion.
81:13 

81:13 Yeah, feel free to let me know. All
81:14 

81:14 right. Thank you so much everyone. I
81:16 

81:16 hope you enjoy the rest of the uh week
81:19 

81:19 and uh yeah, happy coding. All right,
81:22 

81:22 bye-bye. Yeah, thank you.


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 1 of 12

00:04 Surprisingly this is week 10 already
00:07 

00:07 right and uh we will learn about
00:09 

00:09 software engineering
00:13 

00:13 ethics and uh today learning outcome uh
00:16 

00:16 we will learn about um ethics uh what is
00:19 

00:19 the software engineering codes of ethics
00:21 

00:21 what is the intellectual properties
00:24 

00:24 these are the two uh additional uh
00:26 

00:26 reading materials that you can uh check
00:29 

00:29 as well you know the the content of this
00:31 

00:31 lecture is actually based on uh these
00:34 

00:34 two uh materials. Uh the first one is
00:37 

00:37 the um the book ethics for the
00:40 

00:40 information age uh by Michael Quinn. Uh
00:44 

00:44 it is based on the chapter 2 and the
00:46 

00:46 chapter 9 and we will talk about the
00:48 

00:48 software engine code of ethics and the
00:50 

00:50 professional practice as well which is
00:53 

00:53 based on the version 5.2. Mhm. Okay.
00:57 

00:57 First of all, right, uh before we move
00:59 

00:59 on, we need to understand what is the
01:02 

01:02 software engineering and why the ethics
01:04 

01:04 is really important here. Okay. So,
01:07 

01:07 let's say yeah uh when you uh work in a
01:09 

01:09 software development projects, you need
01:11 

01:11 to uh learn to work with the others and
01:14 

01:14 it is part of being a good software
01:15 

01:15 engineers as well. You need to work in a
01:18 

01:18 team, you work within a company, you
01:19 

01:19 work within the society, right? And when
01:22 

01:22 you develop a piece of software actually
01:24 

01:24 it will uh be used by uh millions of
01:27 

01:27 users. So the there is uh a lot of
01:31 

01:31 powers that um you know one piece of
01:33 

01:33 software can impact uh people life you
01:36 

01:36 know and if you watch uh one of the
01:38 

01:38 movie you know with the great power
01:40 

01:40 comes with the great responsibility as
01:42 

01:42 well. So let's assume that you uh go to
01:45 

01:45 the hospital and uh the hospital use uh
01:48 

01:48 one software that uh will automatically
01:51 

01:51 prescribe what is the medication that
01:53 

01:53 you really need. But what if there is a
01:55 

01:55 bug in that the medication software you
01:58 

01:58 know you may get different uh uh
02:00 

02:00 incorrect prescription uh incorrect uh
02:04 

02:04 um medication that kind of thing and
02:06 

02:06 actually it will impact you cause uh
02:08 

02:08 harm to your life. you know you will be
02:11 

02:11 dead as well because of the bug in the
02:14 

02:14 software system. You can think about the
02:16 

02:16 um uh yeah so that kind of thing you
02:20 

02:20 know so the uh the impact of the
02:22 

02:22 software system um uh actually uh it
02:25 

02:25 cost a lot to our life you know and when
02:29 

02:29 we um talk about the quality of the
02:32 

02:32 software projects right software
02:34 

02:34 products we also need to talk about the
02:36 

02:36 quality of the software engineers as
02:38 

02:38 well and there are different quality
02:40 

02:40 attributes for the software products
02:42 

02:42 right we talk about the functionality
02:44 

02:44 correctness whatsoever usability but
02:47 

02:47 what are the quality attributes of the
02:49 

02:49 software engineers. Yeah. So we need uh
02:51 

02:51 these are the a few examples that we
02:54 

02:54 need to think about you know being a
02:56 

02:56 good software engineer is that you
02:59 

02:59 should be uh a hardworking person. You
03:02 

03:02 should be intelligent. You should be
03:03 

03:03 sensible you know make uh uh the right
03:07 

03:07 uh logic reasoning and you should be up
03:10 

03:10 to date. And the most important part is
03:11 

03:11 that you should be ethical as well you
03:13 

03:13 know. So we don't want to hide someone
03:16 

03:16 that is uh uh unethical you know and
03:20 

03:20 this is uh some of the uh example story
03:23 

03:23 you know that's why we need uh everyone
03:26 

03:26 to have uh a good ethics in mind
03:29 

03:29 okay okay let's read this one
03:32 

03:32 together I discover a deadly safety flaw
03:35 

03:35 in our software product so who should be
03:39 

03:39 in who should I inform okay who should I
03:41 

03:41 inform uh this I said no one the stock
03:45 

03:45 would plunge and we would have massive
03:48 

03:48 layoff. Your career would be ruined. Oh
03:52 

03:52 my goodness. Okay. But my negligence,
03:55 

03:55 okay, could cause deaths of a dozen of
03:59 

03:59 customers as well. Yeah, that's right.
04:01 

04:01 So, the first dosen is always the
04:03 

04:03 hardest
04:05 

04:05 one. Yes. So uh some way somehow uh this
04:09 

04:09 person right they just neglect u uh that
04:12 

04:12 kind of uh deadly safety flaw in the
04:15 

04:15 product right which is not good at all.
04:16 

04:16 We should avoid this kind of uh habit
04:20 

04:20 you know uh is not a good practice.
04:23 

04:23 Yeah. So uh let's take a look at another
04:26 

04:26 example. How hard would it be to program
04:29 

04:29 our website to collect
04:32 

04:32 browser history from our visitors? Okay.
04:35 

04:35 how hard it would be to program our
04:38 

04:38 website to collect browser history from
04:40 

04:40 our visitor. Okay. Well, first I would
04:44 

04:44 need to invent some sorts of device that
04:46 

04:46 reverse my sense of right and wrong. So,
04:49 

04:49 are we talking about a week or a month?
04:52 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 2 of 12

04:52 Okay. Then probably the first question I
04:55 

04:55 should ask you is that is this really
04:57 

04:57 ethical or not, right? To collect the
04:59 

04:59 browser history from our visitors. you
05:03 

05:03 know based on this discussion I would
05:05 

05:05 say that is it's not right because this
05:08 

05:08 is a personal data otherwise uh people
05:11 

05:11 will keep track everything what you have
05:13 

05:13 browsing you know so yep uh that's not a
05:16 

05:16 good way as well so um when you uh when
05:20 

05:20 we talk about the ethics right there are
05:22 

05:22 two point of view okay that we need to
05:24 

05:24 that we can consider first uh they call
05:29 

05:29 uh selfish uh point of view so it means
05:31 

05:31 that you only consider about yourself,
05:33 

05:33 your own core values. Do you don't
05:35 

05:35 consider about the other people at all?
05:38 

05:38 But on the other hand, okay, uh it's
05:41 

05:41 called ethical point of view. So that
05:43 

05:43 mean you respect other people and their
05:45 

05:45 core values as well. Back to this
05:47 

05:47 example, right? When we collect the
05:49 

05:49 browser history from our
05:52 

05:52 visitors, that's the their personal
05:54 

05:54 information, right? Then the question is
05:56 

05:56 that are we respecting uh the the
05:59 

05:59 visitor or not? You know that that's how
06:01 

06:01 we respect the other people and their
06:03 

06:03 core values, right? We need to think
06:05 

06:05 about whether they allow us or they are
06:08 

06:08 keen for us to collect the browser
06:10 

06:10 history or not as well. So this is
06:12 

06:12 something that that we need to be
06:14 

06:14 careful when we implement any feature
06:17 

06:17 for each of the feature we need to think
06:18 

06:18 first whether this is uh this is
06:21 

06:21 ethically aligned uh to the uh uh to any
06:26 

06:26 principles you know or morality or not.
06:29 

06:29 Okay.
06:30 

06:30 Yep. All right. So, uh in this line, you
06:34 

06:34 know, we need to to determine whether it
06:37 

06:37 is the good thing or the bad thing. Is
06:39 

06:39 it the the right way or the wrong way?
06:41 

06:41 You know, we normally uh discuss based
06:44 

06:44 on the morality. Okay. Or the ethics.
06:46 

06:46 Okay. And what what does it mean by the
06:49 

06:49 morality? Okay. So, morality is a
06:51 

06:51 principles concerning the distinction
06:53 

06:53 between the right or wrong, the good and
06:55 

06:55 the bad behavior. It is a kind of like a
06:58 

06:58 society rules of conduct, right? And uh
07:02 

07:02 so you know that that's the morality.
07:04 

07:04 Yeah. Are you do you have morality or
07:07 

07:07 not? Yeah. So that that's what we need
07:09 

07:09 to uh that's the capability of a people
07:13 

07:13 to decide whether this is a good or the
07:16 

07:16 bad behavior.
07:17 

07:17 Okay. But ethics is something like more
07:20 

07:20 philosophy. You know it is a branch of
07:22 

07:22 the philosophy that involve
07:24 

07:24 systematizing, defending, recommending
07:26 

07:26 concepts of the right and the wrong pro
07:29 

07:29 uh wrong conduct. Okay. It's more like
07:31 

07:31 um the rational uh examinations of the
07:35 

07:35 morality. Um you know so morality and
07:39 

07:39 the ethics they are different. Morality
07:41 

07:41 is about yourself. You know you can
07:44 

07:44 determine whether uh this is a good or
07:46 

07:46 the bad thing but whether it is alive
07:49 

07:49 with the ethics uh that that's more like
07:51 

07:51 a theory the concept. Yeah. Yep. Again
07:55 

07:55 this is the difference between the
07:56 

07:56 morality and the ethics. Okay. Yeah.
07:59 

07:59 Morality is more practical but ethics is
08:01 

08:01 more
08:02 

08:02 theoretical. All right. But the key
08:04 

08:04 question is that why do we need to study
08:06 

08:06 ethics? Right. So because uh we need to
08:10 

08:10 have uh we need to learn uh we need to
08:12 

08:12 have some principles in mind you know it
08:14 

08:14 is a way to decide uh the best thing to
08:16 

08:16 do when dilemma happens you know and
08:19 

08:19 when the right now there are lots of uh
08:22 

08:22 lots of problems with the new technology
08:24 

08:24 think about the AI so we need to think
08:26 

08:26 about uh whether uh the AI products or
08:31 

08:31 the software products that we deploy to
08:33 

08:33 the millions of users they are uh
08:36 

08:36 ethical totally align with the
08:38 

08:38 principles responsible AI principles
08:40 

08:40 that kind of thing or not or just like
08:42 

08:42 you know we just deploy and we will not
08:46 

08:46 uh have any quality assurance practices
08:48 

08:48 to guarantee that um the product that we
08:51 

08:51 deploy is safely used. Okay. So yeah
08:54 

08:54 that's why we need to be careful about
08:56 

08:56 the ethics because and one day if the
08:59 

08:59 the software that you deploy is not
09:01 

09:01 ethical uh it will cost uh a huge you
09:06 

09:06 you know uh cost million dollars to the
09:08 

09:08 company and the organizations as well
09:10 

09:10 and the reputation as well.
09:12 

09:12 Yep that's right. So this is a few
09:15 

09:15 scenarios right let's think about this
09:17 

09:17 one together.
09:19 

09:19 uh an inspector discover 40 faulty
09:23 

09:23 construction equipment and apply a
09:26 

09:26 violation tag. Okay. Preventing is


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 3 of 12

09:29 

09:29 continue use. Yeah. So think about that.
09:31 

09:31 There's a machine 40 construction
09:33 

09:33 equipment. Okay. This is like a building
09:35 

09:35 site, you know, and some construction
09:37 

09:37 equipment is wrong there. There is a 40
09:40 

09:40 and that's why they apply a violation
09:43 

09:43 tag. Uh warning. This one is not ready
09:45 

09:45 to use. Okay. The inspector, supervisor
09:49 

09:49 and the construction manager will the
09:51 

09:51 case as a minor issue. Wow. In relation
09:54 

09:54 to the safety regulations and order the
09:57 

09:57 tag be removed so that the project would
09:60 

09:60 not be delayed. Okay. The continued use
10:02 

10:02 of the equipment led to the death of a
10:04 

10:04 worker on a turn project. Think about
10:06 

10:06 the suburban rail loop. So who is right?
10:10 

10:10 Who is wrong?
10:12 

10:12 Can you type in the Zoom chat whose
10:18 

10:18 fault? Whose
10:29 

10:29 fault? So I would say right I think the
10:32 

10:32 the inspector did the right thing. They
10:34 

10:34 they apply the violation tag. But here
10:37 

10:37 probably the inspector supervisor and
10:40 

10:40 the construction manager here someway
10:42 

10:42 somehow they will the case as a minor
10:44 

10:44 case you know minor issue. So that's why
10:47 

10:47 probably I would say that uh for this
10:49 

10:49 part um the the the supervisor and the
10:53 

10:53 construction manager may may not be the
10:56 

10:56 right uh person. They are not ethical.
10:59 

10:59 They you know they are the wrong uh
11:02 

11:02 party you know. And the second question
11:05 

11:05 is that whether this is a legal or the
11:07 

11:07 ethical
11:16 

11:16 issues. Yeah. So I think that it could
11:19 

11:19 be both as well. So I didn't I don't
11:21 

11:21 have a chance to check the work health
11:23 

11:23 and the safety app this one. Right.
11:26 

11:26 Yeah. So it could be both. First they
11:28 

11:28 are they may break the the legal issues
11:31 

11:31 and second they are not ethical as well
11:35 

11:35 because uh safety should be the number
11:37 

11:37 one priority you know so yeah in this
11:40 

11:40 case I would say that uh could be both
11:42 

11:42 yeah legal and the ethical issues yeah
11:44 

11:44 they are not a good person to work with
11:46 

11:46 at all
11:47 

11:47 okay all right
11:49 

11:49 next okay scenario two uh trolley
11:53 

11:53 problem okay the trolley what is that
11:56 

11:56 trolley
11:58 

11:58 Consider a person tied to the tram. A
12:02 

12:02 train. Is that a tram or the trolley?
12:05 

12:05 Look like a
12:06 

12:06 tram. Consider a person tied to the
12:09 

12:09 tracks and the a train fast approaching.
12:11 

12:11 Oh my goodness. Okay. This person is
12:14 

12:14 tied to the track. The train is fast
12:16 

12:16 approaching. The train has lost its
12:19 

12:19 driver. Oh my goodness. So, the train is
12:22 

12:22 going to keep going no matter what.
12:24 

12:24 Okay. For our purpose, there is a lever.
12:28 

12:28 So wish, okay, there's a lever on the
12:30 

12:30 train track probably which can be pulled
12:33 

12:33 to divert the train along a different
12:36 

12:36 branch of the tracks. So avoid harming
12:40 

12:40 the person who is tied to the track,
12:42 

12:42 right? And now you are a bystander who
12:46 

12:46 understand the use of the the the switch
12:49 

12:49 the lever and has the capacity to pull
12:52 

12:52 it. Do you have moral duty
12:55 

12:55 responsibility to pull the liver and
12:58 

12:58 thus protect uh save the life of the
13:01 

13:01 person who is tied to the track? Yeah.
13:03 

13:03 Would you do it or not? This is part of
13:05 

13:05 the Okay. Civil engineering Canada.
13:09 

13:09 That's the the case in uh from uh this
13:12 

13:12 one. Engineering Canada. Yep. Would you
13:15 

13:15 do it or not? Mhm. Yeah. In this case,
13:18 

13:18 uh if I were you, yes, definitely. I
13:21 

13:21 think we need to do it, right? to save
13:23 

13:23 uh one people life, they will really
13:26 

13:26 appreciate you. Yep. Mhm. Yeah. So, we
13:28 

13:28 need to say yes here. All right. All
13:30 

13:30 right. I'm I'm
13:33 

13:33 ethical.
13:36 

13:36 Next. No. There might be five people
13:39 

13:39 tied to the other
13:40 

13:40 track. It's not written in the case. So,
13:44 

13:44 yeah, we assume that there is only one.
13:46 

13:46 Okay. Scenario three. Suppose you
13:50 

13:50 install a pirated copy of the game PC
13:53 

13:53 game Cyberpunk uh
13:56 

13:56 201777. Your friend gave this to you. So
13:60 

13:60 technically you did not steal this uh
14:02 

14:02 from any person, right?
14:05 

14:05 Okay. Someone just give me a pirated
14:08 

14:08 copy of the PC game. Okay. I really want
14:11 

14:11 to play this one. What should I do?
14:13 

14:13 Yeah. Are you doing anything wrong?
14:17 

14:17 Yeah, that's the first
14:22 

14:22 question. Am
14:24 

14:24 I someone give it to me? I didn't do
14:27 

14:27 anything
14:28 

14:28 wrong. Is that true or not true? It's
14:32 

14:32 wrong because it is pirated. Yes, that's
14:35 

14:35 right. Yeah. So I start doing it wrong
14:37 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 4 of 12

14:37 because uh uh despite I uh although I
14:42 

14:42 didn't uh steal this uh this uh game uh
14:45 

14:45 from any person, right? But I still use
14:47 

14:47 the uh pirated copy of the PC game. So
14:50 

14:50 it is something that uh uh uh is quite
14:53 

14:53 wrong. Okay, it's not ethical at all.
14:56 

14:56 Who benefits? Okay, who gets hurt? No
14:59 

14:59 one get benefit. No one get hurt anyway.
15:01 

15:01 And does it make a difference if it is a
15:04 

15:04 software from a small startup game
15:06 

15:06 company? Yeah. Um, we should not uh
15:09 

15:09 consider install any uh pirated copy
15:12 

15:12 anyway. What other information might
15:14 

15:14 help you answer this questions? Okay.
15:16 

15:16 No, we don't need anything probably.
15:19 

15:19 Yeah. So, okay. Go back to this one.
15:22 

15:22 Morality. What is moral? What is legal?
15:25 

15:25 And not identical. Yeah. That's a
15:27 

15:27 different thing actually. morality
15:30 

15:30 whether it is legal or not. Uh normally
15:33 

15:33 sometimes the ethical problem arise when
15:36 

15:36 there are different judgment and the
15:38 

15:38 expectation you know for example okay
15:41 

15:41 what extent should an employer or
15:43 

15:43 supervisor directive be the
15:45 

15:45 authoritative guide to an engineer
15:47 

15:47 conduct. Oh okay what does one do when
15:50 

15:50 there are differences in judgment? Yeah.
15:53 

15:53 is an engineer to do more than what it
15:56 

15:56 the specification say. So this is a a
15:60 

15:60 sensitive question already right it's
16:02 

16:02 not just about moral but it's about the
16:05 

16:05 responsibility the the scope that's why
16:07 

16:07 there are rules uh legal uh to protect
16:10 

16:10 the workers uh that there must be a
16:13 

16:13 scope that is agreed between the
16:15 

16:15 supervisor and the employer that kind of
16:18 

16:18 thing. So that's why we have that kind
16:19 

16:19 of things uh to uh protect people and
16:23 

16:23 that's how the software engineering code
16:25 

16:25 of conduct comes in.
16:27 

16:27 Okay. Technically there are different
16:29 

16:29 types of the uh uh code of conduct.
16:32 

16:32 Okay. So it could be a few other study
16:35 

16:35 there's a code of ethics or professional
16:37 

16:37 ethics. There are different uh code uh
16:40 

16:40 to practice uh to follow. Right? And
16:43 

16:43 when we talk about uh the ethics here,
16:47 

16:47 okay, it is part of the profession.
16:50 

16:50 Okay, it it is part of the profession.
16:52 

16:52 When you work as a software engineer, it
16:55 

16:55 is a professional job and ethic is part
16:57 

16:57 of the profession. That's what I mean.
16:60 

16:60 And there must be a standard or
17:03 

17:03 something, right? Because this is a
17:05 

17:05 professional. So what is the the
17:07 

17:07 standard code of ethics for the software
17:09 

17:09 engineers? Okay. Uh that's that's the
17:12 

17:12 one. Okay. Software engineering code of
17:14 

17:14 ethics. Maybe uh I should go back to
17:17 

17:17 this one. That's why we need the the
17:19 

17:19 code of ethics which is a practical
17:21 

17:21 framework for moral decision making
17:24 

17:24 related to the problems that software
17:25 

17:25 engineers may encounter. That's the role
17:28 

17:28 for uh for uh the the code of ethics.
17:33 

17:33 Okay. And it is the the principles of
17:36 

17:36 responsibility that outline how to
17:38 

17:38 promote the public good as well. And the
17:40 

17:40 key point it should be uh this is more
17:42 

17:42 like a share standard everyone need to
17:44 

17:44 follow it provide a support to lots of
17:46 

17:46 people lots of stakeholders it is a
17:48 

17:48 guidance you know and it is also an
17:50 

17:50 inspiration as well it will provide as
17:53 

17:53 an education resources um create a
17:56 

17:56 mutual understanding among uh the
17:59 

17:59 profession okay and yeah that's the
18:02 

18:02 thing that's a key point why do we need
18:04 

18:04 the code of ethics and history here is
18:07 

18:07 that e Computer Society, right? They
18:11 

18:11 create the first uh code of ethics uh
18:14 

18:14 since 1993. Okay. And the ACM also
18:18 

18:18 create in 1993 as well. And later on 3
18:21 

18:21 years after they combine into uh to
18:25 

18:25 include equal numbers of members in a
18:27 

18:27 joint steering committee. Yeah. And the
18:29 

18:29 mission of both SEM and the ITLE E uh
18:32 

18:32 software engineering code of ethics is
18:34 

18:34 that they want to establish the
18:36 

18:36 appropriate uh sets of criteria or norms
18:39 

18:39 right for the professional practice of
18:41 

18:41 software engineering upon which
18:43 

18:43 industrial decisions professions uh
18:46 

18:46 professional certificate educational
18:48 

18:48 curricular can be based on okay that's
18:51 

18:51 quite important otherwise if I were you
18:53 

18:53 right um no sorry I mean uh if there's
18:57 

18:57 no standard here then the key question
18:59 

18:59 is that how can we teach the ethics to
19:02 

19:02 the student properly maybe monach
19:04 

19:04 student uh monach university teach uh
19:07 

19:07 one sets of ethics and probably other
19:09 

19:09 uni also teach differently so there's no
19:12 

19:12 standard and um and it will create
19:15 

19:15 problems in the future okay so that's
19:17 

19:17 why we need this one okay and uh the
19:20 

19:20 three and uh the the
19:22 

19:22 the create the three task for okay uh


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 5 of 12

19:26 

19:26 first uh they want to create the bonnie
19:28 

19:28 body of knowledge and the recommend
19:30 

19:30 practices. Uh they want uh another task
19:33 

19:33 what they focus on the ethics and the
19:35 

19:35 professional practices and another task
19:37 

19:37 what they focus on the education. Okay.
19:40 

19:40 So that's the thing. Okay. We will talk
19:43 

19:43 about the code of ethics. Okay. Um yep
19:47 

19:47 what what is that? What it means right?
19:49 

19:49 So it is uh for the code of ethics uh it
19:53 

19:53 means that software engineers uh shall
19:55 

19:55 commit themselves to making the analysis
19:58 

19:58 specification design development testing
19:60 

19:60 and maintenance of a software a
20:02 

20:02 beneficial and respected profession
20:04 

20:04 right and we need to consider these
20:07 

20:07 eight principles as a software engineers
20:09 

20:09 we need to adhere to these uh eight
20:12 

20:12 principles we focus on the ethics uh in
20:15 

20:15 the public uh aspect client employee
20:18 

20:18 employee Employer product should be
20:20 

20:20 ethical. The judgment should be ethical.
20:24 

20:24 Management should be ethical. Colleagues
20:26 

20:26 they should be ethical and the self
20:28 

20:28 right. Myself should be ethically
20:30 

20:30 aligned with the principles as well.
20:32 

20:32 What does it mean? We will go through
20:34 

20:34 them one by one. Okay. Should be in the
20:36 

20:36 next slide. Yeah.
20:38 

20:38 Anywhere. Yep. So public. So it means
20:41 

20:41 that uh software engineers shall act
20:44 

20:44 consistently with the public interest.
20:46 

20:46 And the public here it means that
20:48 

20:48 software engineers sh blah blah blah
20:50 

20:50 blah blah. I think let me put this way
20:53 

20:53 there are different um code of ethics
20:56 

20:56 here. I'm going to see
20:58 

20:58 whether I have uh a summary of this. I I
21:03 

21:03 think I have a very good video here.
21:05 

21:05 Okay. And I'm going to open it up. Mhm.
21:09 

21:09 That summarize the eight principles.
21:12 

21:12 [Music]
21:22 

21:22 Hello. In this video, I'll talk about
21:24 

21:24 ethics in software engineering. There
21:27 

21:27 are so many people that are using
21:28 

21:28 computers and are affected without even
21:30 

21:30 noticing it. It is extremely important
21:33 

21:33 to know ethics that is related to
21:35 

21:35 design, behavior, and usage of computer
21:38 

21:38 systems. Firstly, software engineering
21:40 

21:40 involves wider responsibilities than
21:43 

21:43 simply the application of technical
21:45 

21:45 skills. Also, software engineers need to
21:48 

21:48 behave in an honest and responsible way
21:50 

21:50 to be respected as
21:52 

21:52 professionals. The code of ethics is
21:55 

21:55 like a guide that software developers
21:57 

21:57 should know. And finally, there is a
21:60 

21:60 large gray area between breaking the law
22:02 

22:02 and morally correct behavior.
22:05 

22:05 The code of ethics provides a set of
22:07 

22:07 principles that is morally correct. The
22:11 

22:11 professional responsibility has several
22:13 

22:13 important parts that are common in
22:14 

22:14 software engineering. First one is
22:17 

22:17 confidentiality. Often software
22:19 

22:19 engineers have access to sensitive and
22:21 

22:21 confidential data. Every professional
22:24 

22:24 engineer always should respect
22:26 

22:26 confidentiality even if formal
22:28 

22:28 confidential agreement is not signed.
22:31 

22:31 You cannot add, change, delete the data
22:33 

22:33 or share it with other people or
22:35 

22:35 companies. Then goes competence. This
22:39 

22:39 part is more complex to manage and
22:41 

22:41 control. Sometimes we can think that we
22:43 

22:43 have enough competence to implement a
22:46 

22:46 solution. But it could appear that we
22:49 

22:49 are not experienced enough. Well,
22:51 

22:51 usually people tend to overestimate
22:53 

22:53 themselves. Another issue is the
22:56 

22:56 intellectual property rights. And here a
22:59 

22:59 big guilty appears again. From one side
23:02 

23:02 the new product cannot violate the
23:04 

23:04 rights of other companies. This means
23:07 

23:07 that engineers should not break the law
23:09 

23:09 while using external resources. On the
23:12 

23:12 other hand, the software should protect
23:13 

23:13 the customers or employees intellectual
23:16 

23:16 property. Be sure that you cannot say
23:19 

23:19 that it was not your job to be
23:21 

23:21 interested in laws, contracts and
23:23 

23:23 similar things.
23:25 

23:25 Definitely it is your responsibility to
23:28 

23:28 know and be interested in intellectual
23:30 

23:30 property rights. And the last one is
23:33 

23:33 computer misuse. Engineers might get
23:36 

23:36 access to clients computers or other
23:39 

23:39 resources. Basically, they can do
23:41 

23:41 everything with that device. For
23:43 

23:43 example, play computer games, set up a
23:46 

23:46 Bitcoin miner, or even install computer
23:49 

23:49 viruses. You should not use these
23:51 

23:51 devices in the way they are not intended
23:53 

23:53 to be used. There is no technical tool
23:56 

23:56 or device to control all these aspects.
23:60 

23:60 That's why ACM or the association of
24:02 

24:02 computing machinery and ILE E or
24:06 

24:06 Institute of Electrical and Electronics
24:09 

24:09 Engineering jointly created the code of
24:12 

24:12 eight ethical principles. They are
24:14 

24:14 related to the behavior of professional
24:16 

24:16 software engineers in decision making.
24:20 

24:20 That includes other people for example
24:23 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 6 of 12

24:23 practitioners, educators, managers,
24:26 

24:26 supervisors and policy makers as well as
24:29 

24:29 trainees and
24:30 

24:30 students. This is a short preamble. As
24:33 

24:33 you may see, the creators of the code
24:36 

24:36 think about software engineering as
24:38 

24:38 being a beneficial and respected
24:41 

24:41 profession with commitment to the
24:43 

24:43 health, safety, and welfare of the
24:46 

24:46 public. In this lecture, I'll shortly
24:48 

24:48 present all principles. For more
24:50 

24:50 detailed information, please open the
24:52 

24:52 link that is shown in the
24:54 

24:54 slide. The first principle is public.
24:58 

24:58 Engineers shall act consistently with
25:00 

25:00 the public interest. No other party of
25:03 

25:03 the project either it is client a user
25:06 

25:06 or an employee is about the public
25:09 

25:09 interest. Engineers need to accept full
25:11 

25:11 responsibility for their own work. For
25:14 

25:14 example, if someone asks to create a
25:16 

25:16 computer virus that could do some damage
25:18 

25:18 to others, you should not do that. The
25:21 

25:21 second principle is called client and
25:24 

25:24 employer and it tells that software
25:26 

25:26 engineers should do what is the best for
25:29 

25:29 the employee and the client by
25:31 

25:31 considering the public interest. Of
25:33 

25:33 course, these two sides often conflict
25:35 

25:35 with each other. One side wants to make
25:38 

25:38 product cheaper, the other side wants a
25:40 

25:40 good quality and your responsibility is
25:42 

25:42 to find an agreement. Keep private any
25:46 

25:46 confidential information gained in your
25:48 

25:48 professional work. Also engineers should
25:51 

25:51 tell the truth even if the project is
25:53 

25:53 going to fail. Another principle is
25:56 

25:56 product. Software engineers shall ensure
25:59 

25:59 that their products and related
26:01 

26:01 modifications meet the highest
26:03 

26:03 professional standards possible. As a
26:06 

26:06 software engineer, you need to strive
26:08 

26:08 for a high quality, acceptable cost and
26:10 

26:10 a reasonable schedule. Also, you should
26:13 

26:13 ensure adequate testing, debugging and
26:16 

26:16 adequate documentation.
26:19 

26:19 The fourth principle is called judgment.
26:22 

26:22 Software engineers shall maintain
26:24 

26:24 integrity and independence in their
26:26 

26:26 professional
26:27 

26:27 judgment. You need to maintain
26:30 

26:30 professional objectivity with respect to
26:32 

26:32 any software or related documents. Also
26:35 

26:35 do not engage any improper financial
26:39 

26:39 practice. Next principle is management.
26:42 

26:42 It tells that managers and leaders shall
26:45 

26:45 subscribe to and promote an ethical
26:47 

26:47 approach to the management of software
26:50 

26:50 development and maintenance. As a team
26:52 

26:52 lead, you need to ensure good
26:54 

26:54 maintenance for any project on which you
26:57 

26:57 work, including effective procedures for
26:59 

26:59 promoting of quality and reduction of
27:03 

27:03 risk. You should be fair to your
27:05 

27:05 employees and realistic in cost,
27:08 

27:08 scheduleuling, quality and outcomes.
27:12 

27:12 profession. We have already discussed
27:14 

27:14 that software engineers should not
27:16 

27:16 underestimate their skills and shall
27:18 

27:18 advise the integrity and a reputation of
27:21 

27:21 the professional consistent with the
27:23 

27:23 public
27:24 

27:24 interest. They need to promote public
27:27 

27:27 knowledge of software engineering and
27:29 

27:29 extend their knowledge by participating
27:31 

27:31 in professional meetings and
27:33 

27:33 publications.
27:35 

27:35 colleagues. Software engineers shall be
27:37 

27:37 fair to and supportive of their
27:40 

27:40 colleagues. Encourage colleagues, assist
27:43 

27:43 them in professional development and
27:45 

27:45 give feedback to their opinions or
27:49 

27:49 concerns. The last principle is self.
27:52 

27:52 Software engineers shall participate in
27:54 

27:54 lifelong learning regarding the practice
27:57 

27:57 of their profession and shall promote an
27:59 

27:59 ethical approach to the practice of the
28:01 

28:01 profession. To summarize, these
28:04 

28:04 principles seek to ask software
28:06 

28:06 engineers to behave ethically and to use
28:09 

28:09 ethical judgment in their work as
28:11 

28:11 opposed to blindly following rules or
28:13 

28:13 client instructions to consider who is
28:17 

28:17 affected by the decision they make and
28:20 

28:20 to put the welfare and safety of the
28:23 

28:23 public above everything else. Thank you
28:26 

28:26 for your attention.
28:28 

28:28 [Music]
28:40 

28:40 That's
28:42 

28:42 right. But somehow
28:45 

28:45 uh yep. Okay. Maybe let's continue. Yep.
28:50 

28:50 There's a summary of the eight
28:51 

28:51 principles of the code ethics. Okay. So
28:53 

28:53 the next topic that I really want to
28:55 

28:55 mention is about the intellectual
28:57 

28:57 property. It is really really important.
28:60 

28:60 So why do we need to study the
29:02 

29:02 intellectual property rights and what is
29:04 

29:04 that? What is the copyright? What is the
29:07 

29:07 copy left? What is the fair use? You
29:09 

29:09 know. Okay. So this is a a very
29:12 

29:12 important topic.
29:13 

29:13 Okay. First uh we need to understand the
29:16 

29:16 the the the term about the conflict of
29:19 

29:19 interest. So let's say that users want
29:22 

29:22 information to be free, want uh to be
29:24 

29:24 able to do what they like and develop uh
29:27 

29:27 user models that reflect this. Okay.


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 7 of 12

29:30 

29:30 What is that examples? This is an
29:32 

29:32 example file sharing service. Okay. Uh
29:35 

29:35 like Dropbox, Google Drive. Um they want
29:38 

29:38 to use and share the protect um okay I
29:42 

29:42 think I understand now. So the conflict
29:44 

29:44 of interest here if you think about the
29:46 

29:46 Dropbox and the Google drive you know
29:48 

29:48 they can uh upload the file anything uh
29:51 

29:51 to the to the server to the Google to
29:54 

29:54 the Dropbox that kind of thing but then
29:56 

29:56 the key question is that uh they are the
29:59 

29:59 creator of that uh that content right so
30:03 

30:03 that should be protected by the creators
30:06 

30:06 okay so that's the intellectual property
30:08 

30:08 that should be uh protected by them okay
30:11 

30:11 who for whoever were created.
30:14 

30:14 Okay. And some way somehow it is quite
30:17 

30:17 difficult uh u that there are some uh
30:21 

30:21 software engineering issues here. Uh for
30:23 

30:23 example, first it's quite difficult to
30:24 

30:24 develop the software that meet this
30:26 

30:26 conflicting interest and it is quite
30:29 

30:29 difficult to convince the users that
30:31 

30:31 somehow uh that that some new model
30:34 

30:34 should be adopted. Let me put this way.
30:36 

30:36 Think about the YouTube. You create a
30:37 

30:37 new video, you add some music, but how
30:41 

30:41 can you how the YouTube as a software
30:44 

30:44 provider, right? YouTube can actually
30:46 

30:46 detect whether the music in your video
30:49 

30:49 break any license or not, you know,
30:51 

30:51 whether it is like a uh it is your own
30:54 

30:54 IP or not. Do you create your own music
30:56 

30:56 for that one or not? Right? So there are
30:58 

30:58 lots of issues as part of the software
31:00 

31:00 engineer that we need to consider and
31:02 

31:02 think about. Okay? And that's why we
31:06 

31:06 need to learn about uh what is the
31:08 

31:08 software pyra. And the software pyra is
31:11 

31:11 the unauthorized copying of the
31:13 

31:13 software. When you develop something,
31:15 

31:15 develop a game, someone just like uh
31:17 

31:17 crack it and copy it and uh and then you
31:21 

31:21 won't get that money from that, right?
31:22 

31:22 So that that's not a good practice at
31:24 

31:24 all. Okay? And piracy diamond blah blah
31:27 

31:27 blah. Okay. Unlicensed software becomes
31:29 

31:29 too risky. So that's why next step is
31:32 

31:32 that we need to learn what is the
31:34 

31:34 license of the software system and uh
31:37 

31:37 any unlicensed software and the malware
31:40 

31:40 can tightly link. Okay. So what I mean
31:43 

31:43 is that when you install any unlicensed
31:46 

31:46 software there could be some malware and
31:48 

31:48 they may want to steal some of your
31:51 

31:51 personal information like credit card
31:52 

31:52 that kind of thing as well. So that's
31:55 

31:55 quite uh dangerous. I mean there is a
31:57 

31:57 risk when you uh install the the the
32:01 

32:01 pirated software. Okay. Yep. So the IP
32:05 

32:05 Yeah. IP normally refers to the creation
32:08 

32:08 of the mind invention uh literary and
32:12 

32:12 artistic work and symbols names image
32:15 

32:15 design used in commerce. Okay. So that
32:17 

32:17 means um whatever you created that's
32:21 

32:21 your IP. Okay. That's intellectual
32:24 

32:24 property. We need to protect it. Okay.
32:26 

32:26 And normally the copyright law or uh it
32:30 

32:30 is used to sec uh for the owners of the
32:34 

32:34 uh creative work uh the exclusive right
32:36 

32:36 to control who makes the copy and make
32:38 

32:38 work derived from the original copy. So
32:40 

32:40 the copyright is the law to protect the
32:43 

32:43 IP. Okay. And normally each of the uh
32:48 

32:48 asset or creation or artifact software
32:51 

32:51 whatsoever there is a fair use doctrine
32:54 

32:54 as well. That mean it is legal to use
32:56 

32:56 copyright that material in certain
32:58 

32:58 situation. It really depends what is the
33:01 

33:01 the license or the copyright that kind
33:04 

33:04 of thing that is allowed.
33:06 

33:06 Okay. Yep. So what is the IP? It is the
33:09 

33:09 the the unique product of the human uh
33:12 

33:12 intellect that has the commercial value
33:14 

33:14 like books, songs, movies, paintings, uh
33:17 

33:17 drawings, software as well. The program,
33:20 

33:20 the algorithms
33:22 

33:22 um and intellectual property is not
33:24 

33:24 something that is a physical uh you know
33:27 

33:27 it is uh something that um is is not the
33:30 

33:30 same. Okay, that's why someone they need
33:32 

33:32 to register the patent that that's the
33:35 

33:35 one way to protect the intellectual
33:37 

33:37 property. Okay. Um yeah so we need to
33:40 

33:40 protect the prop uh the intellectual
33:42 

33:42 property. However there are some
33:44 

33:44 limitation as well. So for example
33:46 

33:46 normally you want um the the IP
33:49 

33:49 protection they only gives the creator
33:52 

33:52 right to their invention uh uh stimulate
33:55 

33:55 the creativity
33:57 

33:57 uh blah blah blah. I don't know what is
33:59 

33:59 this. Okay. Anyway I'm going to jump to
34:02 

34:02 what is the copyright fair use and
34:04 

34:04 software copyright. There is one thing
34:06 

34:06 that I want to emphasize here. Okay,
34:09 

34:09 there are different types of the
34:11 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 8 of 12

34:11 software license. Okay, and probably I'm
34:14 

34:14 going to say that there is this video.
34:17 

34:17 Okay, which is very good. You the right
34:19 

34:19 to install it.
34:26 

34:26 [Music]
34:28 

34:28 Software license is a legal instrument
34:30 

34:30 that gives you the right to install,
34:32 

34:32 use, or otherwise interacts with a
34:34 

34:34 specific computer program under certain
34:37 

34:37 conditions. This permission is granted
34:39 

34:39 to you through the licensing agreement,
34:41 

34:41 which is a contract between you and the
34:43 

34:43 software manufacturer. The licensing
34:46 

34:46 agreement further specifies the terms
34:48 

34:48 and conditions, the usage rights such as
34:51 

34:51 downgrade rights or in other words, the
34:53 

34:53 possibility to use an older version of
34:56 

34:56 the software. Several conditions have to
34:58 

34:58 be met before your software can be
35:00 

35:00 considered licensed. For example, having
35:03 

35:03 a product key doesn't automatically mean
35:05 

35:05 you are legally allowed to use a given
35:07 

35:07 software. You also need to have all
35:10 

35:10 required documents that prove your
35:12 

35:12 software is licensed in a proper
35:17 

35:17 way. As our company is focused mostly on
35:21 

35:21 Microsoft products, I will describe the
35:23 

35:23 three main types of licenses from this
35:25 

35:25 producer. Retail, OEM, and volume.
35:28 

35:28 Retail license, also known as the full
35:31 

35:31 package product, is probably the
35:32 

35:32 simplest type of license. You can buy
35:35 

35:35 the retail product online or in a store,
35:37 

35:37 and you can use the software no matter
35:39 

35:39 if you are a home user or company. OEM
35:42 

35:42 or original equipment manufacturer
35:44 

35:44 license typically accompanies some sort
35:47 

35:47 of hardware. To give you an example,
35:50 

35:50 when you buy a laptop and it comes with
35:52 

35:52 an already installed Windows, the
35:54 

35:54 Windows is most likely with the OEM type
35:56 

35:56 of license. Volume licensing is aimed at
35:60 

35:60 businesses and organizations that need
36:02 

36:02 software products with flexible
36:04 

36:04 management options. Also, ordering
36:07 

36:07 volume products in bulk cuts the costs
36:09 

36:09 even more. Since our company is focused
36:13 

36:13 on the B2B and public sectors, we
36:15 

36:15 provide a volume licensed software which
36:18 

36:18 is the best choice for our business
36:19 

36:19 customers needs. To summarize, each type
36:23 

36:23 of software licensing is suitable for
36:25 

36:25 different type of user. We at Foroscope
36:28 

36:28 understand that it can be hard to
36:30 

36:30 navigate yourself between them. That's
36:32 

36:32 why we are always happy to provide a
36:34 

36:34 free consultation to your company and
36:37 

36:37 help you decide which software product
36:39 

36:39 to choose.
36:45 

36:45 Yep. So that's about software license uh
36:48 

36:48 that are normally used uh in the uh
36:51 

36:51 opensource software projects. Okay. So
36:53 

36:53 for example um this is the high level um
36:57 

36:57 the the first one is more public okay
36:59 

36:59 public domain license that means anyone
37:02 

37:02 is free to use and modify the software.
37:05 

37:05 Sometimes uh they have some limitation
37:07 

37:07 as well like LGPL. You can link to the
37:10 

37:10 open source libraries within your own
37:12 

37:12 software but uh any resulting code can
37:15 

37:15 be licensed under any other types of the
37:17 

37:17 license as well. Okay. Sometimes uh uh
37:20 

37:20 there's a permissive use. Okay. So
37:22 

37:22 permissive license that mean there's a
37:25 

37:25 few restriction or requirement for the
37:27 

37:27 distributions of the or the modification
37:30 

37:30 of the software system as well. There's
37:32 

37:32 a copy left uh is quite restrictive
37:35 

37:35 known as reciprocal license or the
37:37 

37:37 proprietary use. Okay, it which is the
37:40 

37:40 most restrictive use of the software.
37:42 

37:42 Okay, that means you are not eligible
37:45 

37:45 for copying, modifying or distribution
37:48 

37:48 at all. Okay, so it really depends you
37:51 

37:51 know. Yep. So what exactly is the copy?
37:54 

37:54 Uh they said it is uh another play of
37:57 

37:57 the word uh copyright and it is the
37:60 

38:00 practice of using the copyright law to
38:03 

38:03 offer the right to distribute the copies
38:05 

38:05 and modify versions of a work and
38:08 

38:08 requiring that uh the same rights uh to
38:10 

38:10 be preserved in modified versions of the
38:12 

38:12 work as well. Okay, that's a copy left
38:15 

38:15 and it is a general method for making a
38:17 

38:17 creative work as freely available to be
38:19 

38:19 modified and requiring all modify and
38:23 

38:23 extend versions of the creative work to
38:25 

38:25 be free as well. Okay, there's a copy
38:27 

38:27 left. All
38:28 

38:28 right. Okay. Um I'm going to show you
38:33 

38:33 another one as well that I really want
38:35 

38:35 to emphasize. Okay. before we move on.
38:42 

38:42 Okay.
38:45 

38:45 Yep. So, first of all, nowadays, right,
38:48 

38:48 I I what I mean is that this is the end
38:50 

38:50 of the lecture already. It is quite uh
38:53 

38:53 quick. Um I just want to emphasize that
38:57 

38:57 nowadays uh the software uh is not just
38:60 

38:60 the website is not just a static like a
39:02 

39:02 mobile apps but normally we uh
39:05 

39:05 incorporate the uh AI component um uh in


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 9 of 12

39:09 

39:09 the software system right think about uh
39:13 

39:13 let's say you submit a job application
39:15 

39:15 there might be an AI that actually uh
39:18 

39:18 predict whether your job your job
39:21 

39:21 application is qualified or not right
39:23 

39:23 and didn't think about one day
39:26 

39:26 um uh one day uh you get u an an email
39:30 

39:30 notification that hey you are not
39:33 

39:33 eligible uh this decision is made by the
39:36 

39:36 AI then your question probably you may
39:38 

39:38 ask right like why why is that why that
39:41 

39:41 happens to me is that fair or not right
39:44 

39:44 uh that's why uh right now when we
39:46 

39:46 integrate the AI into the software uh
39:49 

39:49 system we need to consider about u this
39:52 

39:52 principle is called responsible AI
39:54 

39:54 principles. Okay, maybe actually I
39:57 

39:57 should um first uh show you the case
40:01 

40:01 about the unfairness or unethical uh
40:05 

40:05 cases in the AI software system.
40:12 

40:12 Okay. Yep. This is the algorithmic bias.
40:16 

40:16 Maybe I will show you this one. Yep.
40:19 

40:19 [Music]
40:30 

40:30 You've likely heard the term artificial
40:32 

40:32 intelligence thrown around the last few
40:34 

40:34 years. AI is the ability of computers
40:36 

40:36 and machines to perform tasks humans can
40:39 

40:39 do and it is all around us. For example,
40:42 

40:42 consider a typical bedroom.
40:47 

40:47 Gmail can autocomplete your sentences as
40:49 

40:49 you are writing an email. When you ask,
40:52 

40:52 "Hey Siri, what is the weather today?"
40:55 

40:55 Your phone lights up to tell you the
40:57 

40:57 weather
40:58 

40:58 forecast. Alexa, along with other voice
41:01 

41:01 processing systems, can also parse audio
41:03 

41:03 input and complete tasks at your
41:06 

41:06 request. AI also has many commercial
41:09 

41:09 uses. Companies can decide who to
41:11 

41:11 interview and hire and banks can approve
41:14 

41:14 or deny loan
41:15 

41:15 applications. If these algorithms are
41:18 

41:18 built correctly, they can increase the
41:20 

41:20 efficiency, reliability, and objectivity
41:22 

41:22 of decision-making
41:24 

41:24 processes. Let's take a closer look at
41:26 

41:26 how banks can use AI. More specifically,
41:30 

41:30 the bank uses machine learning, which is
41:32 

41:32 a branch of AI where algorithms learn a
41:34 

41:34 task by analyzing data instead of using
41:36 

41:36 explicit instructions.
41:39 

41:39 Let's say the bank knows from your
41:41 

41:41 application how many years of education
41:43 

41:43 you have completed. It also knows your
41:45 

41:45 spending habits from your credit card
41:47 

41:47 history. These data features and many
41:50 

41:50 others can be inputed to an algorithm
41:52 

41:52 that decides whether the bank should
41:54 

41:54 lend you money. This algorithm in turn
41:57 

41:57 has been trained with previous data of
41:59 

41:59 customers who have repaid their loans
42:00 

42:00 and those who have not. The training
42:03 

42:03 process uses trends and patterns from
42:05 

42:05 this input data to predict whether a
42:07 

42:07 person will repay the loan. Then by
42:09 

42:09 comparing the predictions with the
42:11 

42:11 actual outcome, the algorithm can be
42:14 

42:14 fine-tuned. This can be done by changing
42:16 

42:16 the weights of nodes or including more
42:18 

42:18 hidden layers of data manipulations. So
42:21 

42:21 when the bank receives someone's
42:22 

42:22 application, it can use the algorithm to
42:25 

42:25 reliably decide whether a loan should be
42:27 

42:27 made.
42:30 

42:30 This is an example of binary
42:32 

42:32 classification where only two types of
42:34 

42:34 results are possible. But real life is
42:37 

42:37 usually more complicated and the bank
42:39 

42:39 can also create an algorithm that
42:40 

42:40 outputs continuous results. For example,
42:43 

42:43 it can output an interest rate. So
42:45 

42:45 someone with a higher chance of repaying
42:47 

42:47 will have a lower interest rate and vice
42:51 

42:51 versa. However, AI is not perfect
42:54 

42:54 because it only learns from a given set
42:56 

42:56 of data. The predictions and outputs are
42:59 

42:59 extremely reliant on what the training
43:00 

43:00 data was like. This means that bad data
43:04 

43:04 can give rise to a bad algorithm. But
43:06 

43:06 not only is the outcome of a bad
43:08 

43:08 algorithm unreliable, it can be
43:11 

43:11 unfair. How could an algorithm possibly
43:13 

43:13 be unfair? First, because data is
43:16 

43:16 accumulated over time, it may contain
43:19 

43:19 historical biases. Second, because data
43:22 

43:22 is also gathered and labeled by humans,
43:25 

43:25 it may contain societal
43:27 

43:27 biases. This means that an algorithm
43:29 

43:29 will be trained to follow the same
43:31 

43:31 biases and treat individuals differently
43:34 

43:34 because of their membership in a certain
43:36 

43:36 gender, race, religion, geographic
43:39 

43:39 location, or other types of demographic
43:41 

43:41 groups.
43:43 

43:43 Rather than looking for accurate
43:44 

43:44 indicators and trends, the algorithm
43:47 

43:47 will then be influenced by these
43:48 

43:48 sensitive attributes in the data and
43:50 

43:50 replicate or even amplify existing
43:54 

43:54 biases. Here are some examples of biased
43:56 

43:56 AI in practice. Natural language
43:59 

43:59 processing is a branch of AI that
44:01 

44:01 studies how machines understand and
44:03 

44:03 analyze human language. Because it is


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 10 of 12

44:06 

44:06 easier for machines to handle numbers
44:08 

44:08 rather than words, we represent words
44:10 

44:10 using vectors of numbers. These are
44:13 

44:13 called word embeddings. Here we
44:15 

44:15 represent the embeddings as vectors in
44:17 

44:17 two-dimensional space. But the logic
44:19 

44:19 behind the embeddings still work the
44:21 

44:21 same way. Meaning is captured by the
44:23 

44:23 direction and magnitude of the vector.
44:26 

44:26 So we can expect the words fairness and
44:28 

44:28 justice to have closely associated
44:30 

44:30 embeddings.
44:32 

44:32 However, researchers found in 2016 that
44:35 

44:35 commonly used word embedding frameworks
44:37 

44:37 contain disturbing gender stereotypes.
44:40 

44:40 An algorithm associated men with the
44:42 

44:42 terms doctor and computer programmer and
44:45 

44:45 women with nurse and housewife after it
44:47 

44:47 was trained on a news database. This
44:50 

44:50 isn't a trivial matter of counting pairs
44:52 

44:52 of words that occur together. In fact,
44:55 

44:55 the term male nurse even occurred more
44:57 

44:57 frequently than female nurse. Instead,
45:00 

45:00 the training process is able to extract
45:02 

45:02 associations, relationships, and biases
45:05 

45:05 that are embedded underneath the raw
45:07 

45:07 text. As a result, when natural language
45:09 

45:09 processing is used to understand an
45:11 

45:11 input sentence or provide word
45:13 

45:13 suggestions, the algorithms output will
45:15 

45:15 be biased. This can get unfair in some
45:18 

45:18 settings. For example, if a company is
45:21 

45:21 hiring recent science PhD graduates and
45:24 

45:24 searches for candidates online, the
45:26 

45:26 search engine's natural language
45:28 

45:28 processing will try to understand its
45:29 

45:29 meaning and look for the closest match.
45:32 

45:32 But this means that a male graduate is
45:34 

45:34 more likely placed first as science is
45:36 

45:36 more closely associated with male names.
45:39 

45:39 As a result, biases and word embeddings
45:42 

45:42 can not only reflect stereotypes but
45:44 

45:44 also further amplify them. Biased
45:47 

45:47 training data sets can also be found in
45:49 

45:49 practice in facial recognition systems.
45:52 

45:52 Last summer, researchers published a new
45:54 

45:54 machine learning tool called Pulse that
45:56 

45:56 generated highresolution images from low
45:59 

45:59 resolution inputs. People quickly found
46:01 

46:01 that Pulse generated white faces much
46:04 

46:04 more often than faces of people of
46:06 

46:06 color.
46:07 

46:07 The fact that this tool was published
46:09 

46:09 without any researchers noticing this
46:11 

46:11 trend of bias showed how the problem of
46:13 

46:13 bias goes far deeper than any data set
46:15 

46:15 or algorithm. It's an issue that
46:18 

46:18 requires conscious awareness and
46:20 

46:20 consideration throughout the building
46:23 

46:23 process. In another striking
46:25 

46:25 demonstration of the problem in 2018,
46:27 

46:27 researcher Joy Balamony found that
46:29 

46:29 facial recognition systems were not able
46:31 

46:31 to detect her face until she put on a
46:34 

46:34 white mask.
46:35 

46:35 Subsequent research by her and other
46:37 

46:37 researchers found that many prominent
46:39 

46:39 facial recognition systems, including
46:41 

46:41 those built by IBM, Amazon, and
46:44 

46:44 Microsoft, were much less accurate for
46:46 

46:46 women and dark-kinned
46:48 

46:48 individuals. This discrepancy in bias is
46:50 

46:50 a big problem when facial recognition is
46:52 

46:52 already so prevalent
46:56 

46:56 [Music]
47:02 

47:02 today. That's right. So yeah that's what
47:04 

47:04 I want to emphasize uh right now AI is
47:07 

47:07 used nowadays uh uh for the facial
47:10 

47:10 recognition whatsoever and there is a
47:13 

47:13 bias in the uh AI system right and what
47:16 

47:16 I mean is that uh in the future or right
47:19 

47:19 now I would say not in the future right
47:21 

47:21 now uh there is uh one thing called
47:24 

47:24 responsible AI principles uh that are
47:27 

47:27 applied into uh many companies uh we
47:30 

47:30 just want to make sure that any software
47:32 

47:32 developed with the AI component are
47:34 

47:34 responsible to the society. Okay. So
47:36 

47:36 probably I'm going to open this one as
47:38 

47:38 an introduction to the responsible AI
47:41 

47:41 principles. Uh you welcome to
47:42 

47:42 introduction to responsible
47:45 

47:45 AI. This course will help you understand
47:48 

47:48 why Google has put AI principles in
47:51 

47:51 place. Identify the need for a
47:53 

47:53 responsible AI practice within an
47:56 

47:56 organization. Recognize that decisions
47:58 

47:58 made at all stages of a project have an
48:00 

48:00 impact on responsible AI.
48:03 

48:03 and recognize that organizations can
48:05 

48:05 design AI to fit their own business
48:07 

48:07 needs and
48:09 

48:09 values. Many of us already have daily
48:12 

48:12 interactions with artificial
48:13 

48:13 intelligence or AI. From predictions for
48:16 

48:16 traffic and weather to recommendations
48:19 

48:19 for TV shows you might like to watch
48:21 

48:21 next. As AI becomes more common, many
48:24 

48:24 technologies that aren't AI enabled may
48:27 

48:27 start to seem inadequate.
48:30 

48:30 Now, AI systems are enabling computers
48:32 

48:32 to see, understand, and interact with
48:34 

48:34 the world in ways that were unimaginable
48:37 

48:37 just a decade ago. And these systems are
48:40 

48:40 developing at an extraordinary
48:42 

48:42 pace. Yet, despite these remarkable
48:45 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 11 of 12

48:45 advancements, AI is not
48:48 

48:48 infallible. Developing responsible AI
48:51 

48:51 requires an understanding of the
48:52 

48:52 possible issues, limitations, or
48:55 

48:55 unintended consequences.
48:58 

48:58 Technology is a reflection of what
48:60 

48:60 exists in society. So without good
49:02 

49:02 practices, AI may replicate existing
49:05 

49:05 issues or bias and amplify
49:08 

49:08 them. But there isn't a universal
49:11 

49:11 definition of responsible AI. Nor is
49:14 

49:14 there a simple checklist or formula that
49:16 

49:16 defines how responsible AI practices
49:18 

49:18 should be
49:20 

49:20 implemented. Instead, organizations are
49:23 

49:23 developing their own AI principles that
49:25 

49:25 reflect their mission and values.
49:28 

49:28 While these principles are unique to
49:29 

49:29 every organization, if you look for
49:32 

49:32 common themes, you find a consistent set
49:34 

49:34 of ideas across transparency, fairness,
49:38 

49:38 accountability, and
49:40 

49:40 privacy. At Google, our approach to
49:43 

49:43 responsible AI is rooted in a commitment
49:45 

49:45 to strive towards AI that's built for
49:48 

49:48 everyone, that's accountable and safe,
49:51 

49:51 that respects privacy, and that is
49:53 

49:53 driven by scientific excellence.
49:56 

49:56 We've developed our own AI principles,
49:59 

49:59 practices, governance processes, and
50:02 

50:02 tools that together embody our values
50:04 

50:04 and guide our approach to responsible
50:07 

50:07 AI. We've incorporated responsibility by
50:11 

50:11 design into our products and even more
50:13 

50:13 importantly, our
50:15 

50:15 organization. Like many companies, we
50:18 

50:18 use our AI principles as a framework to
50:20 

50:20 guide responsible decision- making.
50:23 

50:23 We all have a role to play in how
50:25 

50:25 responsible AI is applied. Whatever
50:28 

50:28 stage in the AI process you're involved
50:30 

50:30 with, from design to deployment or
50:32 

50:32 application, the decisions you make have
50:35 

50:35 an
50:36 

50:36 impact. Therefore, it's important that
50:38 

50:38 you too have a defined and repeatable
50:40 

50:40 process for using AI
50:43 

50:43 responsibly. There's a common
50:45 

50:45 misconception with artificial
50:46 

50:46 intelligence that machines play the
50:48 

50:48 central decision-making role. In
50:51 

50:51 reality, it's people who design and
50:53 

50:53 build these machines and decide how
50:55 

50:55 they're
50:56 

50:56 used. People are involved in each aspect
50:59 

50:59 of AI development. They collect or
51:01 

51:01 create the data that the model is
51:03 

51:03 trained on. They control the deployments
51:05 

51:05 of the AI and how it's applied in a
51:07 

51:07 given context. Essentially, human
51:10 

51:10 decisions are threaded throughout our
51:12 

51:12 technology products. And every time a
51:14 

51:14 person makes a decision, they're
51:16 

51:16 actually making a choice based on their
51:18 

51:18 own values.
51:20 

51:20 Whether it's a decision to use
51:21 

51:21 generative AI to solve a problem as
51:24 

51:24 opposed to other methods or anywhere
51:26 

51:26 throughout the machine learning life
51:27 

51:27 cycle that person introduces their own
51:30 

51:30 set of
51:31 

51:31 values. This means that every decision
51:33 

51:33 point requires consideration and
51:35 

51:35 evaluation to ensure that choices have
51:37 

51:37 been made responsibly from concept
51:39 

51:39 through deployment and
51:42 

51:42 maintenance. Because there's potential
51:44 

51:44 to impact many areas of society, not to
51:47 

51:47 mention people's daily lives, it's
51:49 

51:49 important to develop these technologies
51:50 

51:50 with ethics in
51:52 

51:52 mind. Responsible AI doesn't mean to
51:55 

51:55 focus only on the obviously
51:57 

51:57 controversial use cases. Without
51:59 

51:59 responsible AI practices, even seemingly
52:02 

52:02 innocuous AI use cases or those with
52:04 

52:04 good intent could still cause ethical
52:06 

52:06 issues or unintended outcomes or not be
52:09 

52:09 as beneficial as they could be.
52:12 

52:12 Ethics and responsibility are important,
52:14 

52:14 not least because they represent the
52:16 

52:16 right thing to do, but also because they
52:18 

52:18 can guide AI design to be more
52:20 

52:20 beneficial for people's
52:22 

52:22 lives. At Google, we've learned that
52:25 

52:25 building responsibility into any AI
52:27 

52:27 deployment makes better models and
52:30 

52:30 builds trust with our customers and our
52:32 

52:32 customers customers.
52:34 

52:34 If at any point that trust is broken, we
52:37 

52:37 run the risk of AI deployments being
52:39 

52:39 stalled, unsuccessful, or at worst
52:42 

52:42 harmful to stakeholders those products
52:45 

52:45 affect. This all fits into our belief at
52:48 

52:48 Google that responsible AI equals
52:51 

52:51 successful
52:52 

52:52 AI. We make our product and business
52:55 

52:55 decisions around AI through a series of
52:57 

52:57 assessments and reviews. These instill
52:59 

52:59 rigor and consistency in our approach
53:01 

53:01 across product areas and
53:03 

53:03 geographies. These assessments and
53:05 

53:05 reviews begin with ensuring that any
53:07 

53:07 project aligns with our AI
53:10 

53:10 principles. While AI principles help
53:12 

53:12 ground a group in shared commitments,
53:15 

53:15 not everyone will agree with every
53:17 

53:17 decision made about how products should
53:19 

53:19 be designed
53:20 

53:20 responsibly. This is why it's important
53:22 

53:22 to develop robust processes that people
53:24 


## Week 11 | Transcripts

**Source:** `Week11\Week 11 - Software Engineering Ethics.txt`

**Unit:** Transcript chunk 12 of 12

53:24 can trust. So even if they don't agree
53:27 

53:27 with the end decision, they trust the
53:29 

53:29 process that drove the
53:31 

53:31 decision. In June 2018, we announced
53:35 

53:35 seven AI principles to guide our
53:37 

53:37 work. These are concrete standards that
53:40 

53:40 actively govern our research and product
53:42 

53:42 development and affect our business
53:45 

53:45 decisions. Here's an overview of each
53:48 

53:48 one. One, AI should be socially
53:51 

53:51 beneficial. Any project should take into
53:54 

53:54 account a broad range of social and
53:56 

53:56 economic factors and will proceed only
53:58 

53:58 where we believe that the overall likely
54:00 

54:00 benefits substantially exceed the
54:03 

54:03 foreseeable risks and
54:05 

54:05 downsides. Two, AI should avoid creating
54:08 

54:08 or reinforcing unfair bias. We seek to
54:12 

54:12 avoid unjust effects on people,
54:14 

54:14 particularly those related to sensitive
54:16 

54:16 characteristics such as race, ethnicity,
54:20 

54:20 gender, nationality, income, sexual
54:24 

54:24 orientation, ability, and political or
54:27 

54:27 religious
54:28 

54:28 belief. Three, AI should be built and
54:31 

54:31 tested for safety. We will continue to
54:34 

54:34 develop and apply strong safety and
54:36 

54:36 security practices to avoid unintended
54:38 

54:38 results that create risks of
54:41 

54:41 harm. Four, AI should be accountable to
54:45 

54:45 people. We will design AI systems that
54:48 

54:48 provide appropriate opportunities for
54:49 

54:49 feedback, relevant explanations, and
54:53 

54:53 appeal. Five, AI should incorporate
54:56 

54:56 privacy design principles.
54:59 

54:59 We will give opportunity for notice and
55:00 

55:00 consent, encourage architectures with
55:03 

55:03 privacy safeguards, and provide
55:05 

55:05 appropriate transparency and control
55:06 

55:06 over the use of
55:08 

55:08 data. Six, AI should uphold high
55:11 

55:11 standards of scientific
55:13 

55:13 excellence. We will work with a range of
55:16 

55:16 stakeholders to promote thoughtful
55:17 

55:17 leadership in this area, drawing on
55:19 

55:19 scientifically rigorous and
55:20 

55:20 multiddisciplinary approaches. And we
55:23 

55:23 will responsibly share AI knowledge by
55:25 

55:25 publishing educational materials, best
55:28 

55:28 practices, and research that enable more
55:31 

55:31 people to develop useful AI
55:33 

55:33 applications. Seven, AI should be made
55:36 

55:36 available for uses that accord with
55:38 

55:38 these principles. Many technologies have
55:41 

55:41 multiple uses, so we'll work to limit
55:43 

55:43 potentially harmful or abusive
55:45 

55:45 applications.
55:47 

55:47 In addition to these seven principles,
55:49 

55:49 there are certain AI applications that
55:51 

55:51 we will not pursue. We will not design
55:54 

55:54 or deploy AI in these four application
55:57 

55:57 areas. Technologies that cause or are
55:60 

55:60 likely to cause overall
56:02 

56:02 harm. Weapons or other technologies
56:04 

56:04 whose principal purpose or
56:05 

56:05 implementation is to cause or directly
56:08 

56:08 facilitate injury to people.
56:10 

56:10 Technologies that gather or use
56:12 

56:12 information for surveillance that
56:13 

56:13 violates internationally accepted norms.
56:16 

56:16 and technologies whose purpose
56:18 

56:18 contravenes widely accepted principles
56:20 

56:20 of international law and human
56:23 

56:23 rights. Establishing principles was a
56:25 

56:25 starting point rather than an
56:27 

56:27 end. What remains true is that our AI
56:30 

56:30 principles rarely give us direct answers
56:32 

56:32 to our questions on how to build our
56:34 

56:34 products. They don't and shouldn't allow
56:37 

56:37 us to sidestep hard conversations.
56:41 

56:41 They are a foundation that establishes
56:42 

56:42 what we stand for, what we build, and
56:45 

56:45 why we build it. And they are core to
56:48 

56:48 the success of our enterprise AI
56:50 

56:50 offerings.
