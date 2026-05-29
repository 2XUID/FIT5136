# FIT5136 Transcripts Extract - Part 07 of 10

- Category: `transcripts`
- Week range: Week 7 to Week 8
- Token count (`o200k_base`): 27483
- Scope: Week1-Week11 local course files; `Assignment` excluded
- Output file: `FIT5136_transcripts_part_07_W07-W08.md`
- Extraction note: body text is copied/extracted from the listed local files; Markdown headings were added only for source, page, and chunk navigation.

## Sources Covered In This Part

- `Week7\Week 7 - Software Quality and Testing.txt`
- `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

---

## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 11 of 14

47:09 Okay. As part of the
47:13 

47:13 uh uh SQA process. Okay. So, I'm uh from
47:18 

47:18 the from now I'm going to walk you
47:20 

47:20 through a journey uh to test the
47:23 

47:23 software system, right? From the first
47:25 

47:25 step to the uh the last step as a
47:27 

47:27 software tester. What did they actually
47:30 

47:30 do? Okay. And here's the flow. The first
47:34 

47:34 step is to do the requirement analysis.
47:36 

47:36 Next, plan the test. Test planning. Sec.
47:39 

47:39 Third, decide the test cases. Test
47:41 

47:41 design. Fourth, execute the test. Okay?
47:45 

47:45 If there is a test case failure, then
47:48 

47:48 you can uh report the software defect or
47:50 

47:50 bugs that kind of fix. That's a error
47:53 

47:53 during the runtime. Make sense? Okay. Or
47:55 

47:55 you can retest it. Test again, again,
47:57 

47:57 again, and again, or you can do the
47:59 

47:59 release testing at the end. Okay? What
48:02 

48:02 does it mean by requirement analysis?
48:04 

48:04 That's the step one. Okay.
48:07 

48:07 So if you you know um in the past I have
48:11 

48:11 already mentioned that requirement
48:13 

48:13 consists of two types of the requirement
48:15 

48:15 mainly functional and the nonfunctional.
48:17 

48:17 Okay you have the requirement you need
48:19 

48:19 to
48:22 

48:22 apologies you need to analyze okay uh
48:26 

48:26 that whether it is functional or
48:28 

48:28 nonfunctional and then you can come up
48:30 

48:30 with the test cases. Let's say this is a
48:32 

48:32 an example, right?
48:35 

48:35 You have the requirements for the the
48:38 

48:38 mobile bank application where you have
48:40 

48:40 the user registration and the
48:42 

48:42 authentication. And there's a first
48:44 

48:44 requirement here where user should be
48:46 

48:46 able to register the mobile banking app
48:49 

48:49 using their personal information, create
48:51 

48:51 a secure login whatsoever.
48:53 

48:53 Uh the next requirement is about
48:55 

48:55 authentication. Yeah. And third uh the
48:59 

48:59 fourth one the fifth one that's about
49:00 

49:00 the account management. Okay I think we
49:03 

49:03 should focus only a few one. So
49:06 

49:06 you know the requirement is about user
49:08 

49:08 registration and the authentication. So
49:10 

49:10 the next step is to uh develop the test
49:13 

49:13 plan. Okay. This is the test plan
49:16 

49:16 documentation in the past. Okay.
49:18 

49:18 Normally we need to describe what is the
49:21 

49:21 uh scope, what is the test strategy and
49:24 

49:24 how should we release the software
49:25 

49:25 system that kind of thing. Now the next
49:28 

49:28 step is that you need to translate the
49:31 

49:31 the requirement okay or the user story
49:34 

49:34 into the acceptance criteria that's the
49:36 

49:36 acceptance testing. Does it make sense?
49:40 

49:40 I think I have already mentioned before
49:41 

49:41 that you know there's an epic which is
49:43 

49:43 the high level feature and which could
49:46 

49:46 be you know broken down into multiple
49:48 

49:48 user story
49:50 

49:50 and there are two user stories here that
49:52 

49:52 we want to test or no that we want to
49:54 

49:54 focus as part of the sprint okay for
49:57 

49:57 each of the user story can consist of
49:60 

49:60 multiple acceptance criteria as well.
50:02 

50:02 All right. So um in the waterfall model
50:06 

50:06 we call requirement in AI we call user
50:08 

50:08 story. Okay. Requirement uh in Agi we
50:12 

50:12 call user story and to define you know
50:16 

50:16 acceptance criteria or the definitions
50:18 

50:18 of that that's how we go how we are
50:20 

50:20 going to test whether the user story is
50:24 

50:24 actually completed uh is developed uh
50:27 

50:27 correctly and completely or not. Okay.
50:31 

50:31 Yeah. So that's the user story and the
50:33 

50:33 definitions of that. Let's take a look
50:34 

50:34 at an example. We start from the high
50:38 

50:38 level requirement here. Users should be
50:40 

50:40 able to register for the mobile banking
50:43 

50:43 application using blah blah blah. And we
50:45 

50:45 develop a user story that as an user as
50:48 

50:48 an end user I want to register for the
50:51 

50:51 mobile banking application using ABC so
50:53 

50:53 that I can access my account securely.
50:55 

50:55 All right. And to test this user sorry
50:59 

50:59 there are 10 or 11 step here. Okay blah
51:02 

51:02 blah blah. All right. So you can write
51:04 

51:04 the acceptance criteria. Same to the uh
51:08 

51:08 the next uh uh functional requirement
51:11 

51:11 here. Okay. Another example. And once
51:14 

51:14 you develop the user story you develop
51:16 

51:16 the acceptance criteria. Right. Then you
51:19 

51:19 need to come up with the requirement
51:21 

51:21 traceability matrix where you try to do
51:24 

51:24 the mapping between the requirement you
51:27 

51:27 itemize it or or make it uh you know uh
51:32 

51:32 and a number. Okay. Requirement ID
51:35 

51:35 number one two three that are related or
51:38 

51:38 align with you know the user story ID
51:41 

51:41 one two three whatsoever. and what are
51:43 

51:43 the test cases that are associated with
51:47 

51:47 the with a given user story or a given
51:50 

51:50 requirement ID. Okay, so you develop the
51:52 

51:52 requirement traceability matrix in order
51:55 

51:55 to check whether you execute all of the
51:58 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 12 of 14

51:58 test cases or not and whether you cover
52:01 

52:01 all of the requirement or not. Does it
52:02 

52:02 make sense? Okay,
52:05 

52:05 but for each of the test case here, we
52:07 

52:07 don't know what exactly is the test
52:09 

52:09 case, right? So you can have another uh
52:13 

52:13 you know so you I think we should have
52:18 

52:18 yeah you should have the test case
52:19 

52:19 document okay I'm going to uh come to
52:22 

52:22 this one later okay so the first step
52:25 

52:25 here right you analyze the requirement
52:27 

52:27 back to this one all right you anal anal
52:30 

52:30 you analyze the requirement what exactly
52:33 

52:33 is a requirement is that functional or
52:34 

52:34 nonfunctional can we test it or not you
52:37 

52:37 can write the user story come up with
52:38 

52:38 the acceptance criter criteria and the
52:40 

52:40 definitions of that. The next step is to
52:44 

52:44 uh plan. Okay, do the test plan. The
52:47 

52:47 second step here is to develop the test
52:49 

52:49 plan where you come up with what is the
52:51 

52:51 testing strategies, what is the
52:53 

52:53 objective, when are you going to test
52:55 

52:55 it, that's a schedule, how long does it
52:57 

52:57 take, estimation, uh when are you going
52:60 

52:60 to complete the what is the deadline and
53:02 

53:02 things like that. Okay, that's a test
53:03 

53:03 planning.
53:05 

53:05 All right. So this is a high level
53:07 

53:07 process. Uh as part of the test plan,
53:09 

53:09 you analyze the product. Uh decide the
53:12 

53:12 test strategy. Define the test
53:13 

53:13 objective. Define the test criteria
53:16 

53:16 along with the resource planning. Okay.
53:19 

53:19 Plan the test environment is that
53:21 

53:21 Android OS uh cross browser web browser
53:24 

53:24 or not. Schedule estimation. Okay. And
53:27 

53:27 determine the test deliverables. All
53:29 

53:29 right. So when we talk about the analyze
53:33 

53:33 the product it means that who actually
53:35 

53:35 use the website who are the stakeholder
53:37 

53:37 is that uh what is that used for how it
53:40 

53:40 will work that kind of thing okay
53:42 

53:42 analyze the products what you understand
53:45 

53:45 then you come up with the test
53:46 

53:46 strategies is that unit testing is that
53:48 

53:48 API testing is that integration testing
53:51 

53:51 and things like that you come up with
53:53 

53:53 the test objective right whether you
53:55 

53:55 want to you know make sure that there's
53:57 

53:57 bug free make sure that uh the function
53:60 

53:60 functionality uh the the implement the
54:03 

54:03 implementations of the functionality is
54:05 

54:05 actually complete or correct or
54:07 

54:07 appropriate whatsoever
54:10 

54:10 you define the test criteria okay code
54:12 

54:12 coverage act achieve over something okay
54:15 

54:15 who is going to test it that's a
54:18 

54:18 resource planning is that the tester
54:20 

54:20 role test manager who okay uh plan the
54:24 

54:24 test environment yeah do we need to test
54:26 

54:26 uh set up the test environment or not
54:29 

54:29 okay and you estimate as well how long
54:31 

54:31 does it take to test this one and then
54:34 

54:34 you can determine the test deliverables.
54:36 

54:36 Okay. But once you develop the test
54:39 

54:39 plan, okay, the next step is to decide
54:41 

54:41 the test cases. That's a test design.
54:44 

54:44 When you decide the test cases, there
54:46 

54:46 are roughly eight components that must
54:50 

54:50 exist. Okay. That are involved as part
54:52 

54:52 of the test case.
54:54 

54:54 The first one is a test case ID, just a
54:57 

54:57 unique ID. And then you describe what
54:59 

54:59 exactly is this test case. Okay. Is
55:02 

55:02 there any assumptions or uh as part of
55:05 

55:05 this test case or not? For example, um
55:08 

55:08 do we need to log in uh to something in
55:11 

55:11 order to test this uh to execute this
55:14 

55:14 test case or not? Okay. What is the test
55:16 

55:16 input? This is so important. Okay. Is
55:20 

55:20 there any step to execute that or not?
55:22 

55:22 What is the expected output? Right? Or
55:25 

55:25 what and then what is the actual output?
55:28 

55:28 And then we're going to compare between
55:30 

55:30 the expected output and the actual
55:32 

55:32 output. If they are the same, then we
55:34 

55:34 say okay this test case is pass
55:37 

55:37 otherwise it's called fail. All right.
55:40 

55:40 Okay. Keep in mind I want to emphasize
55:43 

55:43 again to decide the test case the key
55:46 

55:46 point that must exist. Okay. What is the
55:49 

55:49 test input? What is the expected output?
55:52 

55:52 Once you test it, you know what is the
55:54 

55:54 actual output and then you can determine
55:56 

55:56 whether it is pass or fail. Okay.
56:03 

56:03 And once you have test case here in real
56:06 

56:06 world there are so many requirements
56:08 

56:08 there are so many test cases that's why
56:10 

56:10 you need to write into the table here.
56:12 

56:12 Okay. This is called a test case
56:14 

56:14 document. All right let me put this way.
56:18 

56:18 Let's say if you if I want to test a
56:20 

56:20 calculator application, my test case,
56:22 

56:22 okay, could be a= 1, b= 1. That's a
56:26 

56:26 oneplus one. Okay, I want to test the
56:28 

56:28 addition function. That's a test


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 13 of 14

56:30 

56:30 scenarios. And then the expected result,
56:34 

56:34 expected output could be 1 + 1 equal
56:37 

56:37 two. Okay, if I test execute the test
56:40 

56:40 case, uh we will we will want to know
56:43 

56:43 whether the actual result is actually
56:45 

56:45 equal to two or not, right? If yes then
56:48 

56:48 uh pass otherwise fail. Okay. Right. So
56:51 

56:51 once you execute the test cases
56:54 

56:54 unfortunately let's say if my test case
56:58 

56:58 is failed then I need to report the bar.
57:00 

57:00 Okay. So okay back to this one test
57:03 

57:03 execution and the defect reporting. So
57:06 

57:06 when you execute the test there are so
57:08 

57:08 many framework. Okay there are so many
57:09 

57:09 tools and the technique. For this unit
57:11 

57:11 we're going to focus on the uh pi test
57:14 

57:14 only. Okay. I'm going to go through that
57:16 

57:16 part uh I think next week. All right.
57:20 

57:20 So let's say if the there is a bug okay
57:23 

57:23 I test 1 + 1 unfortunately is not equal
57:26 

57:26 to uh then how can we uh write a bug or
57:30 

57:30 uh submit the issue to the to the uh
57:33 

57:33 issue tracking system. Okay. In uh large
57:36 

57:36 uh scale software development projects
57:39 

57:39 they often use issue tracking system.
57:41 

57:41 Okay. to you know manage the issues and
57:45 

57:45 example tools could be at Alas and Jira
57:48 

57:48 Boxilla GitHub okay GitHub issues or
57:51 

57:51 GitLab issues as well okay so why do we
57:54 

57:54 need the issue tracking system its
57:57 

57:57 because uh it's about you want to record
57:59 

57:59 at the archive or keep track of the
58:02 

58:02 status of the box right or the issues
58:04 

58:04 okay and the figure on the right hand
58:07 

58:07 side here uh describe the workflow or
58:10 

58:10 the life cycle of the Jira issue.
58:13 

58:13 Normally we start from okay when you
58:15 

58:15 create a new bug. Okay. New. Yep. Then
58:18 

58:18 you need to assign who should fix the
58:20 

58:20 bug. Okay.
58:23 

58:23 Once you assign to someone, okay, and
58:25 

58:25 then uh you need you want to test it
58:28 

58:28 someone else. You have to test it
58:30 

58:30 whether the bug is resolved or not.
58:32 

58:32 Right? You may want to have like a QA to
58:35 

58:35 verify whether it is actually resolved
58:37 

58:37 or not. Otherwise you can reopen the bug
58:40 

58:40 or if it is verified then the bug can be
58:43 

58:43 closed. Okay. So this is a simple life
58:46 

58:46 cycle of one Jira issue that kind of
58:49 

58:49 thing. And the next question is that how
58:52 

58:52 can we write a bug report effectively.
58:54 

58:54 Okay. First you need to make sure that
58:57 

58:57 the title actually describe what exactly
59:00 

59:00 is the bug right and which components
59:03 

59:03 are involved. Okay. For example, if I
59:06 

59:06 say calculator and then colon incorrect
59:09 

59:09 result of the multip multiplication,
59:11 

59:11 this is super clear and concise that you
59:14 

59:14 know uh the bug is about calculator
59:17 

59:17 application. Uh and then there is
59:19 

59:19 something wrong with the multiplication.
59:21 

59:21 Okay, function
59:24 

59:24 or you should include uh some step to
59:27 

59:27 reproduce the bug as well. Let's say if
59:30 

59:30 this is about you know you want to test
59:32 

59:32 a website okay there are multiple for
59:35 

59:35 example you need to go to the example
59:37 

59:37 url.com you click button A select option
59:40 

59:40 B type something and then click enter
59:43 

59:43 and then once you uh reproduce the bugs
59:47 

59:47 mean that you want the tester or the the
59:50 

59:50 bug fixer to you know reproduce whether
59:53 

59:53 the bug is actually there or not right
59:56 

59:56 and then uh once uh once you include
60:00 

60:00 this kind of uh data then the bug fixer
60:03 

60:03 knows how to fix the bug okay
60:07 

60:07 or okay um the multiplication I think
60:11 

60:11 back to this one okay resulting expected
60:14 

60:14 behavior what do you expect right from
60:16 

60:16 the uh multip uh from the multiplication
60:19 

60:19 let's say if you put the input the um
60:21 

60:21 the test input two multiply by two you
60:24 

60:24 expect four but uh it returns five okay
60:27 

60:27 so this is the uh uh resulting and the
60:30 

60:30 expected behavior. Does it make sense?
60:32 

60:32 Sometimes if you test the website, you
60:34 

60:34 can do the screen recording as well, you
60:36 

60:36 know, or you can provide the console
60:38 

60:38 lock on the network data. Okay. That
60:41 

60:41 kind of thing. Okay. And if you want to
60:43 

60:43 learn more how to write a back report
60:45 

60:45 effectively, you should go to this
60:48 

60:48 website. Okay. Yeah. Or look at this
60:50 

60:50 paper by Thomas Simman.
60:54 

60:54 And this is an example a few more
60:56 

60:56 examples of the Jira GitHub audit lab uh
60:59 

60:59 issue report. Okay. So let's take a look
61:01 

61:01 at the left one. This is a Hadoop
61:05 

61:05 project and there's a uh issue ID. Okay.
61:10 

61:10 Hadoop project dash 16810. So there are
61:14 

61:14 like 16,000 box here. Oh my goodness.
61:17 

61:17 Right. with the title increase entropy
61:20 

61:20 to improve cryptographic randomness on
61:23 

61:23 pre-commit blah blah blah. Okay. All


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 14 of 14

61:25 

61:25 right. I'm not a crypto guy so I don't
61:27 

61:27 know. Okay. What what does it mean by
61:30 

61:30 entropy? But I think it's more about the
61:32 

61:32 uh something information theory. Okay.
61:35 

61:35 What is the t of the bar? Okay. Uh with
61:38 

61:38 what is the t of the issue and they
61:39 

61:39 describe as a bar.
61:42 

61:42 What about the priority? Is that a
61:44 

61:44 blocker? Okay. What is the status of
61:46 

61:46 this bug? Is it in progress or or it has
61:49 

61:49 been done or no one touched anything?
61:52 

61:52 Resolution it is not resolved yet. Okay.
61:55 

61:55 Which version will be fixed? That kind
61:58 

61:58 of thing. All right.
62:00 

62:00 They provide the description, right?
62:02 

62:02 They run blah blah blah. They whatsoever
62:06 

62:06 this could be like you know step to
62:08 

62:08 reproduce the bug and then they also
62:10 

62:10 provide the solution as well. That's a
62:12 

62:12 very good uh bug report. Okay. they
62:14 

62:14 suggest on how to fix the problem. Does
62:17 

62:17 it make sense? Okay. And
62:22 

62:22 this is another buck report template for
62:24 

62:24 the GitHub. Okay. Title you should make
62:26 

62:26 it more meaningful. Okay. Title what is
62:28 

62:28 that? Uh with the ID whatsoever you know
62:32 

62:32 it should include okay step two
62:35 

62:35 reproduce the bar. What is the resulting
62:37 

62:37 expected behavior screen uh recording
62:39 

62:39 and things like that. This is what I
62:41 

62:41 have uh present in the previous slide.
62:44 

62:44 And next one I think this is for the
62:47 

62:47 gitlab. Okay, an example of the buck
62:49 

62:49 report. So you know same
62:52 

62:52 issue issue tracking system uh you can
62:55 

62:55 use uh either Jira, GitHub or the GitLab
62:58 

62:58 issue. Right. But the template is more
63:00 

63:00 about the quality of the content whether
63:03 

63:03 it is helpful or meaningful to the bug
63:05 

63:05 fixer or not. Okay. Right.
63:12 

63:12 Okay, I think any other questions.
63:24 

63:24 Okay. Uh
63:27 

63:27 if there is no question then you know uh
63:30 

63:30 I think that's all for the uh lecture
63:33 

63:33 today. Okay. So just uh to wrap up today
63:36 

63:36 we talk about software quality assurance
63:37 

63:37 and the software testing. We talk about
63:40 

63:40 why software quality assurance is so
63:42 

63:42 important because the bugs are very
63:44 

63:44 costly. You know there are different
63:47 

63:47 quality attributes we should follow uh
63:49 

63:49 ISO IEC25010
63:52 

63:52 there are two types of the quality
63:54 

63:54 attributes functional non-functional
63:56 

63:56 functional quality attributes focus on
63:59 

63:59 the completeness correctness
64:00 

64:00 appropriateness the non-functional
64:03 

64:03 uh quality attributes focus on the
64:05 

64:05 usability reliability availability and
64:08 

64:08 things like that. Okay, there are
64:10 

64:10 different you know software testing
64:12 

64:12 strategies. We talk about software VNV.
64:15 

64:15 Yeah. Waterfall style SQA, shiplap
64:17 

64:17 testing, uh test driven development, AI
64:21 

64:21 testing and devop testing. Okay. Um
64:24 

64:24 and how to you know I talk about the
64:27 

64:27 journey as a software tester how to test
64:30 

64:30 the software system you should uh
64:32 

64:32 analyze
64:35 

64:35 uh the requirement whether it is
64:37 

64:37 functional or non-functional come up
64:39 

64:39 with the the plan what do you want to
64:41 

64:41 test who is going to test design the
64:43 

64:43 test cases you execute the test cases
64:46 

64:46 you know and then you uh write a bug
64:49 

64:49 report okay that's all for today all
64:52 

64:52 Okay. Uh I think next week uh I will
64:55 

64:55 talk about uh details or different uh
64:58 

64:58 software testing technique. I should
65:00 

65:00 focus on the black box and then white
65:02 

65:02 box and things like that. So it will be
65:04 

65:04 more technical. All right. Uh yeah, I
65:07 

65:07 think that's all for the today lecture.
65:10 

65:10 So I hope everyone enjoy and yep uh
65:13 

65:13 that's all for today. Have a good day
65:15 

65:15 everyone.


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 1 of 13

00:10 Okay. All right. Good. Uh welcome
00:13 

00:13 everyone to FIT 5136. Uh this is week
00:16 

00:16 eight. Today we're going to talk about
00:18 

00:18 uh testdriven development, unit testing
00:20 

00:20 and the code coverage. So basically uh
00:23 

00:23 this part uh this lecture is really
00:26 

00:26 aligned with the uh the unit learning
00:28 

00:28 outcome. Uh the the fourth one here we
00:31 

00:31 uh expect the student to be able to
00:34 

00:34 implement execute software testing
00:36 

00:36 strategies to ensure that uh to ensure
00:39 

00:39 the reliability or the functionality
00:41 

00:41 correctness of the develop software
00:42 

00:42 system. All right. And uh by the and
00:47 

00:47 then today we're going to cover about
00:49 

00:49 this uh point which is really align with
00:51 

00:51 the assessment for it is super super
00:54 

00:54 important. All right. uh in the ED SM we
00:57 

00:57 have like multiple unit testing
00:58 

00:58 activities as well. I really uh expect
01:01 

01:01 everyone uh every student to work on
01:03 

01:03 that but I'm going to do the some
01:05 

01:05 hands-on demo today and walk you through
01:07 

01:07 everything. Okay. Um so um this is the
01:12 

01:12 uh typical uh AI uh software development
01:15 

01:15 uh process. All right. As you know that
01:18 

01:18 at the beginning we talk about the
01:19 

01:19 requirement engineering project
01:21 

01:21 management. uh right now you may already
01:24 

01:24 start uh develop the the code uh based
01:26 

01:26 on the given requirement. So the next
01:29 

01:29 step is that how do you ensure that the
01:31 

01:31 code that is being developed is actually
01:34 

01:34 uh functionally correct. Right? So
01:36 

01:36 that's why we need to develop the test
01:38 

01:38 cases and then we can test the software
01:40 

01:40 system to make sure that whatever we do
01:42 

01:42 is actually correct. Okay. And of high
01:44 

01:44 quality. All right. Okay. So yep. Today
01:48 

01:48 we're going to do uh talk about the
01:50 

01:50 testdriven development. unit testing. We
01:52 

01:52 don't do Java, forget about it. We're
01:54 

01:54 going to do the unit testing in Python
01:56 

01:56 instead and then we will do some
01:58 

01:58 hands-on activities together. Okay, so
02:01 

02:01 basically uh what is TDD? Okay, test
02:03 

02:03 driven development. Uh simple um that's
02:07 

02:07 a headline here. Test cases are
02:09 

02:09 developed before the coding start. So
02:11 

02:11 what happen is that when you uh have the
02:14 

02:14 requirement, you need to think about
02:16 

02:16 okay based on this requirement, what
02:18 

02:18 would be the test cases? Okay, let's say
02:21 

02:21 you're going to develop a calculator
02:22 

02:22 application. You have the addition
02:24 

02:24 function, subtraction, multiplication,
02:27 

02:27 and the division. Based on an addition
02:30 

02:30 function, you may thought that okay,
02:33 

02:33 maybe you know 1 + 1 equal 2. So that's
02:35 

02:35 the test cases already. Okay, maybe 2 +
02:38 

02:38 2 equal four. Okay, that's another test
02:40 

02:40 case. All right, so that's a TTD TDD.
02:44 

02:44 You implement the test cases first.
02:46 

02:46 Okay, execute the test to make sure that
02:49 

02:49 it is actually failed because you
02:51 

02:51 haven't start implementing anything. All
02:53 

02:53 right, the code uh is in uh you don't
02:56 

02:56 have the code that's why it is uh
02:57 

02:57 incorrect. Okay, and then you may change
03:01 

03:01 the code until you know uh you pass the
03:04 

03:04 the test cases. Okay, so back to the uh
03:08 

03:08 bullet point here. Okay, test cases are
03:10 

03:10 developed before the coding start. test
03:12 

03:12 cases basically specify and validate
03:15 

03:15 what the code will do. Addition function
03:17 

03:17 we expect 1 + 1 = 2 0 + 0 = 0 or -1 + -1
03:23 

03:23 equal minus2. All right, we want to
03:25 

03:25 ensure that each uh functionality uh I
03:28 

03:28 know sorry for each of the functionality
03:30 

03:30 or the method right you create the test
03:33 

03:33 cases first. Okay. And then if the test
03:37 

03:37 fail it means that uh you need the new
03:39 

03:39 code uh to to be implemented so that you
03:43 

03:43 pass the test case. Okay. Uh with this
03:46 

03:46 kind of uh development uh paradigm uh it
03:49 

03:49 helps you avoid the code duplication. So
03:52 

03:52 that means a small amount of code is
03:54 

03:54 written each time in order to pass the
03:56 

03:56 test rather than you know boom at once.
03:59 

03:59 Okay. So that's a basic uh concepts of
04:03 

04:03 the TDD. Okay. as I yeah mentioned uh um
04:07 

04:07 the TDD basically it is uh uh originated
04:12 

04:12 from uh or developed by Kent Beck. Okay.
04:14 

04:14 So he said that test code tends to be
04:17 

04:17 more cohesive and less carbo than the
04:20 

04:20 code in which testing is not a part of
04:22 

04:22 the intimate coding cycle. Okay. So if
04:25 

04:25 you can write a test for what you are
04:27 

04:27 about to code then you should don't uh
04:30 

04:30 shouldn't even be thinking about coding.
04:32 

04:32 Okay. For example, think about the
04:34 

04:34 addition function. You don't know what
04:36 

04:36 would be the expected input. You don't
04:38 

04:38 know what would be the expected output.
04:40 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 2 of 13

04:40 How can you actually code something?
04:42 

04:42 Does it make sense? So, the test uh
04:44 

04:44 should appear first, right? That's why
04:48 

04:48 uh it helps you to uh think or
04:52 

04:52 understand the requirement more than it
04:54 

04:54 should be. Okay. If you have the
04:56 

04:56 requirement and you then you start jump
04:60 

04:60 >> Oh, sorry. Okay. Can you mute everyone?
05:04 

05:04 Okay. Yeah. Um, so if you have uh what
05:07 

05:07 is that? I lost my mark. So if you have
05:09 

05:09 the requirement and then you just jump
05:11 

05:11 into the coding sometimes uh you don't
05:13 

05:13 know exactly what is expected uh input
05:16 

05:16 what would be the expected output. So
05:18 

05:18 that's why TDD helps you a lot here. All
05:21 

05:21 right. And to implement uh uh or adopt
05:25 

05:25 the TDD practice uh the unit test should
05:29 

05:29 be developed first. You don't want to
05:31 

05:31 develop the end to end. Okay. No, you
05:33 

05:33 need test first. Okay. Based on the
05:35 

05:35 atomic function there. Okay. The unit
05:37 

05:37 function the sorry the the the method or
05:40 

05:40 the function. What will be the input
05:42 

05:42 argument? What will be the return
05:43 

05:43 values? That kind of thing. Okay. So in
05:46 

05:46 chart again check uh look at the this
05:49 

05:49 loop. All right. Write first step write
05:51 

05:51 a failing test. Second make the test
05:53 

05:53 pass. And third you refactor the code.
05:56 

05:56 Okay. To to make sure that everything is
05:58 

05:58 all right. Yeah. Okay. As I told you
06:01 

06:01 addition function for the calculator,
06:03 

06:03 you already thought that uh the test
06:05 

06:05 case would be 2 + 2 equ= 4. Easy like
06:09 

06:09 that. So the benefits of the TDD is that
06:12 

06:12 it gives you the instant feedback. When
06:14 

06:14 you write the test, you write the code,
06:17 

06:17 the code is fail, you know exactly where
06:19 

06:19 the problem is. Without the test like
06:22 

06:22 back to the traditional way you have the
06:24 

06:24 code you have no way how to test you
06:27 

06:27 don't know what the problem is sometimes
06:29 

06:29 the function looks correct but it is
06:31 

06:31 actually wrong right sometimes you
06:33 

06:33 didn't handle the edge case okay then
06:35 

06:35 it's wrong that kind of thing all right
06:38 

06:38 so TDD uh it becomes a better
06:40 

06:40 development practices as well because uh
06:43 

06:43 it encourage the uh yourself to
06:45 

06:45 decompose the problems into the m
06:47 

06:47 manageable uh that is uh manageable uh
06:51 

06:51 uh development task so that you can you
06:54 

06:54 know focus on the small thing. All
06:55 

06:55 right.
06:57 

06:57 And it also provide uh context in which
07:00 

07:00 a low-level design decisions are made as
07:02 

07:02 well. All right. And yeah, so that's why
07:06 

07:06 there are lots of benefits here. Okay.
07:09 

07:09 Yeah, it helps you with the quality
07:11 

07:11 assurance as well because uh you write
07:13 

07:13 the test then you write the code that
07:16 

07:16 means your code has been tested already
07:18 

07:18 and then it tells you the code coverage
07:21 

07:21 that means how many lines in the Python
07:23 

07:23 file have been executed or touched by
07:26 

07:26 the code whether it meets your
07:28 

07:28 expectation or not because when you
07:30 

07:30 write the test you know what would be
07:32 

07:32 the expected output right and yeah so it
07:36 

07:36 helps you with the uh quality assurance
07:38 

07:38 and lower rework effort uh lower uh
07:42 

07:42 lower technical debt uh easier to
07:44 

07:44 maintain as well. Okay. So there are
07:46 

07:46 lots of benefits here. However,
07:49 

07:49 everything has pros and con.
07:52 

07:52 Um sometime developers uh perceive that
07:56 

07:56 uh it is a little bit counterproductive
07:58 

07:58 and very hard to learn right. Sometime
08:00 

08:00 requirements is not clear. Sometime the
08:02 

08:02 the project is really big the
08:04 

08:04 requirement is really big. Then the
08:06 

08:06 question is that how can we implement
08:08 

08:08 the test cases before we actually do the
08:11 

08:11 coding right? Uh TDD does not often
08:14 

08:14 include an upfront design. Yes,
08:16 

08:16 sometimes uh uh the the we can only test
08:19 

08:19 the functionality of the code but how
08:22 

08:22 can we test the design right? That
08:24 

08:24 that's an open problem as well. So uh
08:27 

08:27 sometime it's a bit difficult to write
08:29 

08:29 the test cases for the hard to test code
08:31 

08:31 as well. like let's say you have uh an
08:33 

08:33 OO function O5
08:36 

08:36 or or you have like I need initialize I
08:39 

08:39 need file that kind of thing like how
08:41 

08:41 can we test that that kind of thing
08:42 

08:42 right okay so uh there's a pros and con
08:46 

08:46 uh it helps you uh better understanding
08:48 

08:48 of the requirements but and uh reduce
08:52 

08:52 the time no sorry like it helps you
08:54 

08:54 produce the test cases up front as well
08:57 

08:57 however sometime it is a little bit hard
08:59 

08:59 to uh write the test cases at the
09:02 

09:02 beginning. So it might take some time
09:04 

09:04 okay for for a beginning a be a
09:07 

09:07 beginner.
09:09 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 3 of 13

09:09 Okay. Now I think the next question is
09:12 

09:12 that how uh should we uh write the test
09:15 

09:15 case and as I mentioned uh last week uh
09:18 

09:18 there are different levels uh of the uh
09:22 

09:22 testing. If you remember the testing
09:24 

09:24 pyramid uh we start from the highest
09:27 

09:27 level end to end uh integration test uh
09:30 

09:30 system test and down to the lowest level
09:33 

09:33 the unit testing. Okay. So the unit
09:36 

09:36 testing is a process in which the
09:37 

09:37 smallest testable parts of the software
09:40 

09:40 system is actually yeah test. Okay. So
09:43 

09:43 that's how you want to test the unit
09:45 

09:45 level and normally the unit uh for the
09:48 

09:48 Python uh ecosystem we consider the
09:51 

09:51 function. Okay. or the method. So the
09:54 

09:54 purpose of the unit testing is that you
09:56 

09:56 want to verify the accuracies of uh each
09:59 

09:59 sections of the code. You don't want to
10:01 

10:01 you know test the end to end uh and
10:05 

10:05 otherwise you miss everything. Okay. And
10:08 

10:08 then you want to have the separate
10:09 

10:09 independent sections of the code. First
10:12 

10:12 it when you test the atomic uh function
10:14 

10:14 it helps you uh decide each of the
10:17 

10:17 function have its own uh single
10:20 

10:20 responsibility. It helps you uh with the
10:23 

10:23 design patterns and things like that as
10:25 

10:25 well. Okay. Uh otherwise think about you
10:28 

10:28 have like a one big function okay with
10:30 

10:30 thousand lines of code then there will
10:33 

10:33 be you know like maybe 1 million test
10:36 

10:36 cases that are associated uh to that uh
10:39 

10:39 function. All right. Okay. So there are
10:42 

10:42 lots of purpose here. And then if you
10:45 

10:45 want to align the unit testing with the
10:48 

10:48 uh modern software developments or pull
10:50 

10:50 request or everyone use the pull request
10:52 

10:52 right uh so basically you start with the
10:56 

10:56 uh development okay and then you write
10:58 

10:58 the unit test or if you apply the TDD
11:01 

11:01 okay so you start with the unit test and
11:03 

11:03 then write the code okay either way is
11:06 

11:06 fine and then you submit the the code
11:08 

11:08 and the test together
11:10 

11:10 not submit I mean you first you should
11:12 

11:12 run locally Okay, don't treat the CI/CD,
11:16 

11:16 okay, server as a test execution. Okay,
11:19 

11:19 so first you run the test locally for
11:22 

11:22 example using the pi test and then once
11:25 

11:25 you are happy with the test you submit
11:27 

11:27 everything okay uh create a pull request
11:29 

11:29 and put it into the CI/CD uh uh or
11:33 

11:33 GitHub or GitLab, right? Basically with
11:36 

11:36 the CI/CD they're going to execute the
11:38 

11:38 test and everything check whether it is
11:40 

11:40 passed or failed and then once it is
11:42 

11:42 passed then you can merge the code.
11:44 

11:44 Okay. I'm going to talk about the pull
11:46 

11:46 request and the CI/CD later as well.
11:48 

11:48 Yeah. Okay. So the there are some key uh
11:52 

11:52 principles here. All right. Uh one
11:55 

11:55 second. Yep. Okay.
12:06 

12:06 Okay, there are some key principles.
12:09 

12:09 Okay, uh first you want to uh try to
12:12 

12:12 ensure that um with the unit testing you
12:15 

12:15 want to ensure that the functionality of
12:16 

12:16 each of the component works in
12:19 

12:19 isolation. Isolation means that the
12:22 

12:22 addition function itself it is actually
12:24 

12:24 correct. The subtraction uh function
12:27 

12:27 itself is actually implemented
12:29 

12:29 correctly. the multiplication so far and
12:32 

12:32 so forth. Okay, let's say uh if you uh
12:36 

12:36 apply the concepts of the software
12:38 

12:38 testing into a car. Okay, with the car
12:42 

12:42 you have steering wheels, you have lots
12:45 

12:45 of components within the car, right?
12:48 

12:48 When you want to uh do the unit test on
12:50 

12:50 a car, it means that the wheel steering
12:53 

12:53 wheel is actually works fine. Okay. Or
12:56 

12:56 the wheels. Okay. The wheels uh with the
12:58 

12:58 tires that kind of thing, it it is
13:00 

13:00 actually work correctly. Okay. However,
13:03 

13:03 when you do the integration test, it
13:06 

13:06 means that you want to check whether the
13:09 

13:09 steering wheels it can actually turns
13:12 

13:12 the wheel. Okay. When you turn the
13:14 

13:14 steering wheel to the left, the wheel is
13:17 

13:17 actually turn left. Okay. That's a
13:18 

13:18 integration test. However, when you want
13:21 

13:21 to do the system testing on a car, okay,
13:25 

13:25 it means that okay, based on the driving
13:27 

13:27 scenario,
13:29 

13:29 can we actually drive a car? Okay, on a
13:32 

13:32 highway, that kind of thing. And then
13:34 

13:34 the air conditioning also work, the
13:36 

13:36 radio also work, I can turn on the
13:38 

13:38 headlight, I can do lots of thing.
13:40 

13:40 That's the system test on a car. Okay,
13:44 

13:44 without test this kind of thing
13:46 

13:46 properly, what will happen? You drive a
13:49 

13:49 car, got a car crash. Okay, when the
13:51 

13:51 rain uh when the rain uh is coming,
13:54 

13:54 let's say think about the self-driving
13:55 

13:55 car. When the condition driving
13:58 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 4 of 13

13:58 condition has a heavy rain, the car
13:60 

13:60 doesn't stop. Okay, go with the full
14:02 

14:02 speed. You're going to get fire and it
14:03 

14:03 is really unsafe at all. Okay, so um
14:06 

14:06 that's why uh testing uh is uh the
14:10 

14:10 testing concept is really uh important
14:12 

14:12 in real world, right?
14:15 

14:15 And
14:16 

14:16 yeah, I already emphasized uh how it is
14:20 

14:20 beneficial. Okay. So, basically when you
14:22 

14:22 validate each of the individual piece uh
14:24 

14:24 it could reduce the errors when uh
14:26 

14:26 integrating the pieces together later as
14:29 

14:29 well. All right.
14:31 

14:31 Okay. Any questions so far everyone?
14:35 

14:35 Any questions?
14:40 

14:40 Any questions?
14:50 

14:50 system testing feels like a small scale
14:52 

14:52 piloting. Ah that's right. Okay. So uh I
14:56 

14:56 think um you are quite correct.
14:59 

14:59 Basically we try to when we do the
15:02 

15:02 system testing we try to combine
15:05 

15:05 test like multiple components together.
15:07 

15:07 Okay. in a more complex scenarios,
15:09 

15:09 right? Rather than just, you know, 1
15:11 

15:11 plus 1 equal two or not, when we do when
15:14 

15:14 we do the uh system test, it's about can
15:17 

15:17 we do plus minus, multiplication,
15:20 

15:20 division, integration, that kind of
15:23 

15:23 thing. Multiple complex operation
15:25 

15:25 together. Yeah. So that's that's the
15:27 

15:27 points of the system testing. Yeah.
15:30 

15:30 Which is different from the user
15:32 

15:32 acceptant testing. Okay. When we do the
15:34 

15:34 user acceptant testing as you remember
15:37 

15:37 we have the requirement we have the
15:39 

15:39 acceptant testing scenarios we let the
15:42 

15:42 client test that kind of thing. Okay.
15:44 

15:44 Whether it meets the acceptance criteria
15:46 

15:46 or not. Okay. Okay. Now next when we
15:50 

15:50 decide the test cases we need to break
15:52 

15:52 down into the smallest component and I'm
15:55 

15:55 going to unpack today. All right. Given
15:58 

15:58 one test case how does it look like?
16:01 

16:01 First you need the test case ID. Okay.
16:04 

16:04 Sometime yeah when we uh test case ID
16:07 

16:07 may be important when you do the uh uh
16:11 

16:11 what is that the uh user acceptant
16:13 

16:13 testing you have a given requirement
16:15 

16:15 maybe it is mapped to 10 uh test
16:17 

16:17 scenarios that kind of thing. Okay. So
16:19 

16:19 that might help. Okay. Uh but normally
16:23 

16:23 uh you should describe what is the
16:25 

16:25 purpose of the test cases as well. Okay.
16:27 

16:27 this test case uh the purpose of this
16:30 

16:30 one is to test what okay whether a given
16:32 

16:32 test case requires any assumptions or
16:35 

16:35 not okay let's say you want to uh uh how
16:40 

16:40 can I say uh access some premium
16:43 

16:43 features and you need a login as an
16:45 

16:45 assumption so that means uh this kind of
16:49 

16:49 conditions the login successful should
16:51 

16:51 be met before we test uh or execute the
16:54 

16:54 test cases okay that's the assumption
16:56 

16:56 sometimes you need it. But the most
16:59 

16:59 important part is the test input. What
17:02 

17:02 is the expected input into the unit
17:05 

17:05 here? Okay, if you have a function,
17:09 

17:09 okay, without the input, you don't need
17:11 

17:11 to test. Okay, because uh maybe that
17:13 

17:13 function just print hello world. Okay,
17:15 

17:15 you don't need you have don't have
17:16 

17:16 input. What do you want to test here? So
17:19 

17:19 that's why the test input is one of the
17:21 

17:21 mandatory uh requirement when you come
17:23 

17:23 up with the test case. Okay. And for you
17:27 

17:27 uh user acceptant testing sometime you
17:29 

17:29 may need the step to be executed as
17:31 

17:31 well. Let's say you want to test the UI.
17:33 

17:33 Okay. Optional. And another most
17:36 

17:36 important one is the expected output.
17:38 

17:38 When you have the input here, okay, into
17:40 

17:40 the black box, what would be the
17:42 

17:42 expected output? Okay. And once you
17:45 

17:45 execute the test, you really want to
17:47 

17:47 know what is exactly is the actual
17:50 

17:50 actual output. Okay. when you execute
17:52 

17:52 the test. Okay, so that's the the point.
17:56 

17:56 Okay, you have the test input, you have
17:57 

17:57 the expected output. Once you execute
17:60 

18:00 it, you have the actual output and then
18:03 

18:03 basically you evaluate whether the test
18:06 

18:06 is actually pass or fail. That's it.
18:09 

18:09 Okay.
18:11 

18:11 So
18:13 

18:13 where I should mention a little bit
18:14 

18:14 about pass and fail. Passing test case
18:18 

18:18 doesn't mean that either one is correct.
18:20 

18:20 Okay. Failing test case also doesn't
18:23 

18:23 mean that either one is correct. What do
18:25 

18:25 I mean? Okay, let's say okay I'm going
18:28 

18:28 to give you something. Uh what about I
18:34 

18:34 uh just uh yeah okay maybe I'll just
18:37 

18:37 talk here. Okay, let's say add. Okay,
18:40 

18:40 I'm talking about addition function and
18:43 

18:43 you have a, okay, and the b. Maybe the
18:47 

18:47 first uh test case I say 1 + 1. Okay, it
18:51 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 5 of 13

18:51 should equal uh two.
18:56 

18:56 Okay, 1 + 1 equal to. This is a good
18:58 

18:58 test case. Okay, and what about I have
19:00 

19:00 another one. One and then minus one.
19:04 

19:04 What is expected? Okay, expect that to
19:07 

19:07 be zero. But what if I say one? Okay, I
19:11 

19:11 implement it wrong. Okay, so my point is
19:13 

19:13 that let's say you the first version.
19:16 

19:16 Okay, addition function. Let's say you
19:17 

19:17 return okay a + b. The first test case
19:22 

19:22 it is passed because 1 + 1 equal to the
19:25 

19:25 second test case it is fail. Normally
19:28 

19:28 people expect that ah my test case is
19:31 

19:31 fail my code is bucky.
19:34 

19:34 So question to everyone is my is my code
19:37 

19:37 baky or not?
19:44 

19:44 Can you say something in the sum?
19:52 

19:52 Hello.
19:55 

19:55 Do you get what I am I am talking? Uh
19:58 

19:58 maybe I'm I'm going to repeat again.
19:60 

19:60 Okay. I have a addition function a that
20:03 

20:03 takes the input integer a and b. We
20:06 

20:06 implement return a plus b. Okay. With
20:09 

20:09 the first test case one and one. Okay.
20:12 

20:12 As a a and b, it returns two. Is it
20:15 

20:15 expected? Is this correct? Correct.
20:18 

20:18 Right? 1 + 1 equal to. But if I execute
20:21 

20:21 another test case 1 minus one, this test
20:25 

20:25 case is fail. What's wrong with me? Can
20:28 

20:28 someone help me debug?
20:41 

20:41 Sure. 1 + 1 equal to okay uh thank you
20:44 

20:44 so much Neo 1 - 1 okay equal one. That's
20:48 

20:48 wrong because the expected value is
20:50 

20:50 zero. That's correct. So my point that I
20:52 

20:52 really want to tell everyone is that
20:55 

20:55 when you fail the test case, it doesn't
20:57 

20:57 mean that the implementation is
20:60 

20:60 incorrect. Sometime your own test case
21:02 

21:02 is actually incorrect. Okay? It doesn't
21:06 

21:06 mean that every time that you have the
21:07 

21:07 test cases is always correct. Sometime
21:10 

21:10 you may forget something, right? So my
21:12 

21:12 point test fail could be the test case
21:15 

21:15 is wrong. It doesn't mean that the code
21:17 

21:17 is wrong. Okay, good. Very good.
21:20 

21:20 However, if we uh implement and return a
21:24 

21:24 minus b. Okay, let's say a minus b.
21:27 

21:27 Yeah, a minus b. And now with this uh
21:31 

21:31 the first test case, it becomes fail.
21:33 

21:33 Now, okay, we know that the test case is
21:36 

21:36 correct but the implementation is wrong.
21:39 

21:39 Okay. So my point that I really want to
21:42 

21:42 tell everyone test case is fail. Don't
21:45 

21:45 blame the code. Maybe you check your
21:47 

21:47 test cases first. Okay. whether it is
21:49 

21:49 correct or not. Yeah. F. Yep. Okay.
21:54 

21:54 Oops. Sorry. Okay.
21:60 

21:60 Yep. Next. Okay. There. Um, and then how
22:04 

22:04 should we test? Uh, I should mention
22:07 

22:07 something. What about the Python? Okay.
22:11 

22:11 So, I'm going to talk about the
22:12 

22:12 assertion in Python later. All right.
22:14 

22:14 Because we do not uh care about Java.
22:17 

22:17 Okay. Forget about it. Okay. Yeah. Then
22:20 

22:20 the next question, what should we test?
22:22 

22:22 Okay.
22:24 

22:24 When we come up with the test cases, you
22:26 

22:26 need to think about multiple scenarios.
22:29 

22:29 All right. For example, positive
22:30 

22:30 testing. Okay. Positive case when we
22:33 

22:33 expect a uh I mean 1 + 1 it should equal
22:37 

22:37 two. Okay. A plus uh a plus b it should
22:39 

22:39 equal something, right? But we should
22:42 

22:42 apply the negative uh testing scenarios
22:44 

22:44 as well. For example,
22:47 

22:47 let's say uh you want to do the uh
22:50 

22:50 division and the constraint is that uh
22:55 

22:55 we should not divide anything by zero.
22:58 

22:58 Am I right? Okay. So you may want to
23:00 

23:00 test that part as well. Let's say if we
23:03 

23:03 take the input uh let's say one divide
23:06 

23:06 by zero, how should we handle this case?
23:09 

23:09 What would be the return value? All
23:10 

23:10 right, boundary testing. Okay, it really
23:15 

23:15 um it is uh suitable when we accept uh a
23:19 

23:19 range of the input. Okay, let's say if
23:22 

23:22 you want to uh verify how can I say uh
23:27 

23:27 test. Okay, let's say we're going to
23:29 

23:29 conver implement a function to convert
23:31 

23:31 the your mark your GPA your web score.
23:34 

23:34 Okay, your your GPA no sorry your your
23:37 

23:37 grade into uh credit uh sorry pass
23:40 

23:40 credit DHD that kind of thing. Okay,
23:43 

23:43 that's a range, right? Like 50 to 59 is
23:47 

23:47 pass. And then you consider about the
23:50 

23:50 boundaries. Yeah. What do you do you
23:52 

23:52 really want to test? Is the uh 49 50 51
23:56 

23:56 something like that. Okay. I'm going to
23:58 

23:58 go into the details later. Okay, that's
23:60 

23:60 the boundary testing.
24:02 

24:02 State bed testing. Sometimes uh the the
24:06 

24:06 application or the software system has a
24:09 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 6 of 13

24:09 state machine. Okay.
24:11 

24:11 for example, an online store ensuring
24:13 

24:13 that uh adding an item uh transitions a
24:16 

24:16 shopping cart from empty to has item
24:18 

24:18 whatsoever. So my my point is that let's
24:20 

24:20 say you have a an online shopping okay
24:22 

24:22 application and then there's a state
24:26 

24:26 right you cannot pay without an empty
24:30 

24:30 shopping cart okay you should have like
24:32 

24:32 a a shopping cart with some at least one
24:35 

24:35 uh item in the cart and then you can do
24:38 

24:38 the payment and then you can do the uh
24:41 

24:41 delivery that kind of thing that's like
24:43 

24:43 stay machine make sense okay uh
24:47 

24:47 exploratory testing Okay. So rather than
24:50 

24:50 you uh predefine a set of the test cases
24:53 

24:53 basically basically exploratory testing
24:56 

24:56 you just yeah give this application to
24:58 

24:58 the tester. Okay can you test something
25:01 

25:01 randomly explore? It's not really
25:03 

25:03 efficient. It's not systematic at all.
25:05 

25:05 Okay.
25:07 

25:07 But how to decide the test cases? Okay.
25:09 

25:09 First decide the test scenario and then
25:12 

25:12 you write the test case. Okay. What is
25:14 

25:14 the test uh scenario? Basically it is a
25:17 

25:17 high level descriptions of what it
25:18 

25:18 should be test addition function. Yeah,
25:21 

25:21 that's a simple mathematic 1 + 1 equal
25:24 

25:24 to and then once you come up okay now uh
25:28 

25:28 let's say this require uh this scenario
25:30 

25:30 is about the login okay to log in you
25:33 

25:33 have uh two inputs right username and a
25:36 

25:36 password let's say this is a fourdigits
25:38 

25:38 uh login function you can come up with
25:41 

25:41 four test uh scenarios for example first
25:44 

25:44 one uh the input should have a valid
25:47 

25:47 username valid password valid username
25:50 

25:50 invalid password, invalid username,
25:52 

25:52 valid password. So basically all of the
25:54 

25:54 combinations once you have that uh test
25:57 

25:57 scenarios in a systematic way and then
25:60 

25:60 you can derive or come up with the test
26:03 

26:03 cases that are aligned with that test
26:06 

26:06 scenarios. Okay, for example, yeah, with
26:09 

26:09 the valid username, valid password, it
26:11 

26:11 can be like yeah, you know, test case
26:13 

26:13 number one, number two, number three,
26:15 

26:15 number four.
26:16 

26:16 And however
26:18 

26:18 this is only the positive test cases,
26:21 

26:21 right? Because uh the requirement says
26:23 

26:23 that it requires four digits uh
26:27 

26:27 passcode. Okay, lock in function. 1 2 3
26:29 

26:29 4 1 2 3 Okay, it's kind of like invalid
26:33 

26:33 password. But you may want to test like
26:36 

26:36 the character. What about the input
26:38 

26:38 character? What about semicolon spatial
26:41 

26:41 character? That kind of thing, right? Or
26:44 

26:44 emoji. Okay. So have you thought about
26:47 

26:47 that what about how the function should
26:49 

26:49 uh handle that kind of uh uh improper
26:53 

26:53 input. Okay. Yeah.
26:56 

26:56 So that's the thing. Okay. What about
26:59 

26:59 what about another scenarios? Okay.
27:02 

27:02 Another example. Let's say this is uh we
27:05 

27:05 want to test an e-hill application.
27:08 

27:08 Think about you go to the uh hospital.
27:10 

27:10 You need to uh fill the form. Okay.
27:13 

27:13 That's a patient record with the name,
27:16 

27:16 last name, address whatsoever. And there
27:19 

27:19 might be one question which is really
27:23 

27:23 about uh check the demographics whether
27:25 

27:25 you are an Aboriginal or tourist rate
27:28 

27:28 Icelander people or not. All right,
27:30 

27:30 that's indigenous.
27:33 

27:33 So based on what I know, Australia
27:35 

27:35 indigenous people. There are two
27:37 

27:37 distinct cultural groups. Okay, either
27:40 

27:40 no not either. I mean there are two
27:43 

27:43 aboriginals or tourist race Icelander
27:46 

27:46 people. All right.
27:48 

27:48 So that means uh we need to come up with
27:51 

27:51 uh the positive uh scenarios and the
27:54 

27:54 negative scenarios in real world what
27:57 

27:57 they can be they can be aboriginal only
28:00 

28:00 okay or tourist race I lander only or
28:04 

28:04 yes I'm both okay I am both a original
28:07 

28:07 and the tourist race Icelander. Okay,
28:10 

28:10 I'm confirming uh both people. Okay,
28:12 

28:12 both both group both cultures. But what
28:16 

28:16 it cannot be okay when let's say this is
28:19 

28:19 a tick box. Okay, check box. What if a
28:23 

28:23 user pick no and also yes original
28:26 

28:26 together that's a negative scenarios
28:29 

28:29 because the form should not take that
28:31 

28:31 kind of uh condition. Does it make
28:33 

28:33 sense? The form should not take no and
28:36 

28:36 the yes terrestress Icelander together
28:40 

28:40 or no and the both. Does it make sense?
28:42 

28:42 Okay. Yeah. Any questions everyone
28:48 

28:48 based on this example?
28:50 

28:50 This is how you come up with the test
28:52 

28:52 scenarios. Once you get the test
28:54 

28:54 scenarios then you come up with the test
28:56 

28:56 cases. Okay. That's a flow
28:58 

28:58 101 very un 101. If you understand what
29:03 

29:03 I am talking so far, can you give me
29:05 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 7 of 13

29:05 thumbs up or or say yeah. Oh, good.
29:13 

29:13 Okay. All right.
29:16 

29:16 Yep. Thank you so much. Uh yeah, we got
29:18 

29:18 a few thumbs up. Yeah. Okay. Now, next
29:21 

29:21 uh example. Yeah. Let's say uh yeah, I
29:25 

29:25 love Jim. Okay, I really want to go to
29:27 

29:27 gym. Uh, make sure that myself is
29:29 

29:29 healthy.
29:31 

29:31 However, gym nowadays, huh, they do not
29:35 

29:35 allow for young people to go. Okay. My
29:38 

29:38 kids cannot go or or uh they they uh
29:42 

29:42 they do not allow like elderly uh to
29:44 

29:44 attend the gym as well. Yeah, you know,
29:46 

29:46 over 65 years old. This is just a
29:48 

29:48 hypothetical scenarios. Okay. It's not
29:50 

29:50 real. But uh I mean for gym uh if uh
29:54 

29:54 someone is older than 65 maybe they
29:56 

29:56 afraid that uh something will fall down
29:58 

29:58 into the head and they may have an
30:00 

30:00 accident have a bad news about the you
30:03 

30:03 know uh gym. Yeah. Some senior people
30:06 

30:06 die at the gym. Huh. It's bad news. They
30:08 

30:08 don't want it at all at all. So that's
30:10 

30:10 why the membership uh the membership
30:12 

30:12 only allows uh that's a requirement.
30:15 

30:15 Okay. Only allow a person between 18
30:19 

30:19 years old and the 65 years old. Okay.
30:20 

30:20 And let's say this is an integer.
30:23 

30:23 We don't know how to implement it. Okay.
30:26 

30:26 But let's say based on this uh
30:28 

30:28 specification, how should we come up
30:30 

30:30 with the test cases? Okay. Let's do it
30:32 

30:32 together. And the spec here is that we
30:35 

30:35 expect return true if a person age is
30:38 

30:38 between 18 to 65 or false otherwise.
30:41 

30:41 Okay. Return just a boolean value. Easy.
30:44 

30:44 What I would do the next step. All
30:45 

30:45 right. You need to draw a line. Okay.
30:49 

30:49 This is a this is a range of the value.
30:52 

30:52 The technique that you're going to apply
30:53 

30:53 here is a boundary value testing. All
30:55 

30:55 right, boundary value analysis. So you
30:59 

30:59 have the age. Okay, uh the requirement
31:01 

31:01 is 18 and the 65. I'm going to draw like
31:04 

31:04 this. Okay, 18 and the 65 and basically
31:08 

31:08 during this range is going to return
31:10 

31:10 true otherwise it return false. Okay.
31:14 

31:14 All right. However, uh in real world
31:17 

31:17 scenarios, there's a constraint. Can
31:19 

31:19 anyone younger than zero years old? It's
31:22 

31:22 impossible, right? So, I would say that
31:24 

31:24 that's a zero as well. Okay, this is
31:26 

31:26 what we need to test. Okay, let's do uh
31:29 

31:29 come up with the test scenarios, right?
31:32 

31:32 Uh so, what do we need to test here?
31:35 

31:35 Something like extremely invalid
31:37 

31:37 invalid. Okay, age cannot be negative.
31:40 

31:40 That's the scenario one. Okay, maybe how
31:43 

31:43 should I do it here? Uh, yep, yep, yep,
31:47 

31:47 yep, yep. Number one. Okay, that's a
31:49 

31:49 scenario one. Another scenario is that
31:52 

31:52 between zero to something. Okay, so
31:56 

31:56 oopsie what is that? Okay, zero what?
32:02 

32:02 Why I cannot draw it here?
32:06 

32:06 Yeah. So the second uh scenario is
32:08 

32:08 between 0 to 17. Okay. And the third
32:11 

32:11 scenario is between 18 to 65. That's a
32:14 

32:14 positive scenarios and we expect the
32:16 

32:16 results uh the the expected outcome to
32:19 

32:19 be true. And the last one is anyone
32:23 

32:23 which is older than 65 years old. Okay.
32:27 

32:27 So we have four scenarios randomly come
32:29 

32:29 up with the test cases. Okay. Minus 5,
32:31 

32:31 10, 25 and the 75. And then we expect
32:35 

32:35 the uh and then we just write down what
32:38 

32:38 is the expected uh output. Okay. So, a
32:41 

32:41 question in the zoom. Uh,
32:46 

32:46 yeah. Okay. You didn't miss anything.
32:48 

32:48 All right. Thank you so much. Yeah.
32:49 

32:49 Okay. Good. Um,
32:53 

32:53 all right. So, this is how you come up
32:55 

32:55 with the test cases. Okay. Uh, however,
32:60 

32:60 uh, you want to make sure that uh your
33:03 

33:03 test cases is uh effective enough. And
33:06 

33:06 what does it mean by effective is that
33:09 

33:09 it should be the minimize okay you want
33:12 

33:12 to minimize the numbers of the test
33:13 

33:13 cases as as much as possible but you
33:16 

33:16 should maximize the code coverage it
33:18 

33:18 means that how many lines of code that
33:20 

33:20 have been executed by the test cases all
33:23 

33:23 right and to make sure that it is
33:26 

33:26 effective right I'm going to give
33:28 

33:28 another scenarios that is really like
33:30 

33:30 nonsense okay we have an age okay zero
33:34 

33:34 to whatsoever 65 And then I come up with
33:37 

33:37 a very nonsense scenarios. Okay, I'm
33:39 

33:39 going to test I have like 100 test
33:41 

33:41 cases. I'm going to test between 0 to 99
33:45 

33:45 something like that. Do we need
33:47 

33:47 everything? Okay, between uh zero and
33:50 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 8 of 13

33:50 the 70. Do we need everything? No.
33:52 

33:52 Right. So that's why we try to cut uh
33:56 

33:56 the numbers of the test cases as much as
33:58 

33:58 possible, but we also achieve the
34:00 

34:00 highest numbers of the code coverage.
34:02 

34:02 Okay, so that's a key point. We should
34:05 

34:05 not test everything exhaustedly test.
34:08 

34:08 It's impossible. It takes too long. We
34:10 

34:10 cannot test like forever. Okay. We need
34:13 

34:13 to ship the feature tomorrow. We need
34:15 

34:15 something just enough in uh test cases
34:18 

34:18 to achieve the highest code coverage. So
34:21 

34:21 there are a few principles here. Okay.
34:23 

34:23 How many? 10. Okay. First, the test
34:26 

34:26 cases should be simple. All right. If
34:29 

34:29 the function is simple, the test is
34:31 

34:31 simple. If the function is too complex,
34:34 

34:34 then the test cases is way too complex.
34:36 

34:36 Let's say you have a calculator app and
34:40 

34:40 then the addition function takes input
34:42 

34:42 100 arguments. How can you actually test
34:44 

34:44 that? Right? It doesn't make any sense.
34:46 

34:46 Okay? So that's not a good design. You
34:50 

34:50 should keep the end user in mind. Okay?
34:52 

34:52 You want to come up with the test cases
34:54 

34:54 that are realistic. Okay? Refx the real
34:57 

34:57 world scenarios. This is what would be
34:59 

34:59 the potential inputs from the end user
35:02 

35:02 perspective and that's why you want to
35:04 

35:04 test that and make sure that user will
35:07 

35:07 get the expected output as it should be.
35:09 

35:09 Okay, once you execute the test you want
35:12 

35:12 to avoid the repetition. Okay, you don't
35:15 

35:15 want to implement like okay test the H
35:17 

35:17 minus 5 for 10 times. Why do we need to
35:20 

35:20 execute the H minus 5 for 10 times? It
35:23 

35:23 doesn't make any sense. Do not assume it
35:26 

35:26 means that don't assume anything that uh
35:29 

35:29 it will be correct. All right. Can I
35:31 

35:31 assume that the input will be integer
35:34 

35:34 always? No. What if I input the uh how
35:39 

35:39 can I say uh into this function as a
35:42 

35:42 boolean values as a character as a
35:44 

35:44 string. Okay. So
35:47 

35:47 uh yeah do not assume everything. Okay.
35:50 

35:50 You want to ensure that you achieve 100%
35:52 

35:52 code coverage. You want to make sure
35:54 

35:54 that uh every test is identifiable. You
35:58 

35:58 want to use the testing technique. I'm
36:00 

36:00 going to talk about that as well. Self
36:02 

36:02 cleaning is clean. Test is really clean.
36:05 

36:05 Clearly understand from the first look.
36:08 

36:08 You don't want to implement the test
36:09 

36:09 like lots of complex if else logic.
36:12 

36:12 Okay. For example, if the user log in
36:14 

36:14 and he is the VIP, I'm going to do this.
36:17 

36:17 Otherwise, they're going to do that.
36:18 

36:18 Like, oh my goodness. Okay. uh the test
36:22 

36:22 is repeatable. That means don't use the
36:25 

36:25 random function. All right? Otherwise,
36:27 

36:27 you don't uh the test is not repeatable
36:30 

36:30 at all. It should be peer reviewed by by
36:32 

36:32 your uh cohort um by by your uh other uh
36:36 

36:36 team members that kind of thing. Okay.
36:39 

36:39 All right.
36:41 

36:41 Do we need to do battery testing for our
36:43 

36:43 example? Yes. I mean, I'm going to talk
36:46 

36:46 about the battery value testing in the
36:48 

36:48 next uh probably next week. Yeah, in
36:50 

36:50 details uh which is really about
36:53 

36:53 blackbox testing. I'm pretty sure. Yeah,
36:55 

36:55 if I remember correctly. Yeah. So my
36:57 

36:57 point this is just a random example.
37:00 

37:00 Okay. It's not efficient enough. Okay.
37:03 

37:03 That's why I want to show it here. But
37:05 

37:05 how to make it more efficient and
37:07 

37:07 effective? Yep. Next week. Okay. So the
37:10 

37:10 purpose of the today lecture is really
37:12 

37:12 about the unit testing in Python. So um
37:17 

37:17 unit test uh it is a library or it is
37:21 

37:21 also known as a pyunit as well. It is a
37:24 

37:24 comprehensive uh testing framework uh
37:26 

37:26 for writing the unit test in python. It
37:29 

37:29 provide a full of the testing feature
37:32 

37:32 test fixture test discovery whatsoever.
37:35 

37:35 Okay. All right everyone uh maybe I'm
37:38 

37:38 going to walk you through a few step
37:40 

37:40 here and then I'm going to do the demo.
37:42 

37:42 Okay. You can read the the this slide
37:44 

37:44 later as well.
37:46 

37:46 The first step that you really need to
37:48 

37:48 do okay um is that
37:51 

37:51 uh you need to know what is the method
37:54 

37:54 to be test. Let's say I have a
37:56 

37:56 calculator class. I have uh the I need
38:00 

38:00 initialization uh method init
38:02 

38:02 initialization. I have the addition
38:04 

38:04 function return a plus b. Sounds good.
38:08 

38:08 Sounds easy. Okay. you have you already
38:10 

38:10 have the method to be test and then you
38:13 

38:13 move on to what uh you want to write the
38:16 

38:16 test method. Okay, the test method
38:18 

38:18 normally start with uh test underscore.
38:21 

38:21 Okay, the file name test underscore when
38:24 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 9 of 13

38:24 you execute the pi test it will
38:25 

38:25 automatically find any files that start
38:29 

38:29 with the test underscore it will be
38:31 

38:31 executed. Okay, that's a classic no.
38:35 

38:35 The first thing that you need to do with
38:37 

38:37 this test file is that you import the
38:40 

38:40 unit test library. Okay, we're going to
38:42 

38:42 use the unit test library. And then you
38:44 

38:44 create a test class. So basically you
38:47 

38:47 can create this one can be any name. All
38:49 

38:49 right, test calculator. Okay, that's the
38:51 

38:51 purpose of uh of uh this uh test class.
38:55 

38:55 Okay, you want to you don't want to use
38:58 

38:58 like test C. Okay, because test C you
39:00 

39:00 don't know what is that C. So that's why
39:04 

39:04 yeah you want to make sure that the the
39:06 

39:06 the every uh variable namings are
39:09 

39:09 actually meaningful. All right. So once
39:12 

39:12 you define the test calculator class
39:15 

39:15 here you inherit uh the unit test case
39:19 

39:19 uh library. Okay. You create uh you
39:22 

39:22 inherit the test calculator from the
39:24 

39:24 unit test uh library.
39:27 

39:27 So that's how you create the uh the
39:30 

39:30 first test class and then you test
39:33 

39:33 whether this O okay this class this
39:37 

39:37 object can be initialized or not right
39:40 

39:40 so first that's the first uh purpose of
39:42 

39:42 the uh no sorry the first uh purpose of
39:46 

39:46 this uh test case test we want to test
39:48 

39:48 whether the class initialization from
39:50 

39:50 the calculator library is successful or
39:53 

39:53 not okay and then you want to create a
39:56 

39:56 test method Right. Wait. What is that?
40:00 

40:00 Once you create uh uh a calculator um
40:05 

40:05 what is that? The uh initiate the class
40:07 

40:07 here you want to invoke the method add.
40:10 

40:10 Okay. Whether 1 + 2 equal you know
40:13 

40:13 return to the result and return tree or
40:16 

40:16 not. And to write uh to test uh in
40:19 

40:19 Python normally we need to write an
40:21 

40:21 assert function. Okay. Assert mean you
40:24 

40:24 want to test uh with uh assert equal. It
40:28 

40:28 means that you want to test whether the
40:30 

40:30 expected output from the result is equal
40:34 

40:34 to the actual no I talk I sorry reverse
40:40 

40:40 reverse okay you want to test whether
40:43 

40:43 the actual output from the addition
40:45 

40:45 function here the result is equal to the
40:49 

40:49 expected output that we have or not.
40:51 

40:51 Okay, 1 + 2 it should equal three. Okay,
40:55 

40:55 so that's how you run the test case.
40:58 

40:58 Okay, that's how you write the test
40:60 

40:60 case. Okay, once you come up with this
41:02 

41:02 test case, then you want to check
41:06 

41:06 whether
41:08 

41:08 uh whether the the the test uh whether
41:12 

41:12 the code is actually uh successfully
41:14 

41:14 executed or test or not. And the way
41:16 

41:16 that you do is to check the code
41:18 

41:18 coverage. Okay. To check the code
41:21 

41:21 coverage, there are multiple ways. All
41:22 

41:22 right. First, uh easy way you just run
41:26 

41:26 the the run Python on the test file.
41:29 

41:29 Python test calculator.py. Okay. And
41:33 

41:33 then dot dot here. It means that there
41:36 

41:36 are two test cases. Okay. If it shows
41:39 

41:39 dot then it means it run two test uh two
41:42 

41:42 test and then it pass. If one is fail,
41:45 

41:45 then it will show F like this. Okay, it
41:49 

41:49 will tells you which test case is fail.
41:52 

41:52 However, when you execute the test file,
41:54 

41:54 it only shows uh whether it can be
41:57 

41:57 executed successfully or not or how many
41:59 

41:59 test cases are pass or fail. But it
42:02 

42:02 doesn't shows how many lines get
42:04 

42:04 executed. Okay. And to check uh how many
42:08 

42:08 lines get executed, you need to run the
42:11 

42:11 code coverage. Okay. The way you run the
42:14 

42:14 code coverage, how you you need to use
42:17 

42:17 the coverage.py. Okay. Do I have
42:19 

42:19 anything here? No. Okay. Let's do it
42:22 

42:22 together.
42:24 

42:24 Uh, so I put the link, okay, in the
42:29 

42:29 slide 26 and it should be accessible by
42:32 

42:32 everyone. Okay, I give uh an example.
42:36 

42:36 Let's do it together. All right. Uh, you
42:39 

42:39 just go to the unit testing in Python
42:41 

42:41 activities. This one I already uh
42:44 

42:44 developed the instruction. Okay. We have
42:47 

42:47 again repeat again we have the python
42:49 

42:49 file calculator.py P. We have the test
42:52 

42:52 method. The test pie. The first thing
42:54 

42:54 that we need to do uh uh what is that?
42:58 

42:58 Implement uh the addition function.
43:01 

43:01 Return a plus b. Okay. And then we run
43:04 

43:04 the test and see something. Okay. Code
43:06 

43:06 coverage. It tells you how many lines
43:09 

43:09 are covered. Okay. And to execute the
43:11 

43:11 code coverage, normally you just run
43:14 

43:14 coverage run. Okay. And the test file
43:16 

43:16 run coverage report. it will tells you
43:19 

43:19 the report to uh for the sakes of
43:22 

43:22 convenience. Okay, I already embed uh uh
43:25 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 10 of 13

43:25 run.sh the bash file here into the run
43:28 

43:28 button. Okay, so for student what you
43:31 

43:31 need to do just click the button. All
43:33 

43:33 right, magic. Okay, so let let's take a
43:37 

43:37 look uh at the results of this one
43:40 

43:40 together. Okay,
43:43 

43:43 uh what is that again? when I run the
43:47 

43:47 code coverage here. Uh run the test
43:49 

43:49 calculator. Okay, we have two test cases
43:53 

43:53 that's why it shows dot dot. Okay, pass
43:56 

43:56 means I didn't return anything. That's
43:58 

43:58 why the test case test is passed. Okay,
44:00 

44:00 but if let's say if I return none or
44:05 

44:05 return false. Let's see. I don't know.
44:08 

44:08 Okay, something is wrong. Okay, because
44:12 

44:12 uh I I don't know something is wrong.
44:14 

44:14 This is not executable at all. Okay.
44:16 

44:16 That's why test case is fail. Okay. And
44:20 

44:20 uh Yep. Yep. So
44:25 

44:25 pass.
44:27 

44:27 Why it is fail? Yeah. Yep. So it's fail.
44:31 

44:31 And
44:34 

44:34 if we apply the testdriven development.
44:36 

44:36 Okay. What we need to do first? We
44:39 

44:39 implement the test cases first and then
44:41 

44:41 we check whether the code is correct or
44:43 

44:43 not. Okay. So, because I have a good um
44:48 

44:48 what is that example here, I'm going to
44:50 

44:50 do the same. This is a calculator class.
44:52 

44:52 We want to test whether the uh
44:55 

44:55 initializations of this class is
44:57 

44:57 successful or not. So, what I would do,
44:59 

44:59 okay, is uh let's do calculator.
45:03 

45:03 Okay. Equal to calculator. All right.
45:08 

45:08 Run. Oh, sounds good. Looks like this
45:11 

45:11 test case is correct. Okay. Actually
45:14 

45:14 this one I didn't test anything just I
45:16 

45:16 need. Yeah the but the next one is the
45:18 

45:18 real test. Okay. Uh yeah.
45:22 

45:22 So one if you want to test whether the
45:24 

45:24 addition function is correct or not.
45:26 

45:26 Let's say result equal to calculator
45:30 

45:30 add. Let's create a new test case. All
45:33 

45:33 right we expect that self assert. Okay.
45:37 

45:37 Equal.
45:40 

45:40 Okay. First second you just look at the
45:42 

45:42 documentation, right? Uh
45:45 

45:45 uh first the first one is the uh
45:47 

45:47 expected uh no sorry the what is that
45:50 

45:50 the actual output. So that would be the
45:52 

45:52 result and the second parameter here is
45:55 

45:55 the actual output not not the actual
45:58 

45:58 expected output. So that would be 10.
46:01 

46:01 And the message here could be just uh
46:04 

46:04 some message to help you understand why
46:06 

46:06 do we need this one. But I will just say
46:08 

46:08 yeah 5 + 5 = 10. I expect 5 + 5 = 10.
46:15 

46:15 All right. I have the test case. Okay.
46:18 

46:18 When you run the asset equal, it means
46:20 

46:20 that uh what is that? What is it? We
46:23 

46:23 expect the result from the app 5 + 5 to
46:26 

46:26 be equal 10. But right now it shows
46:30 

46:30 assertion error. It means that it
46:32 

46:32 returns what is that? None rather than
46:35 

46:35 10. because I expect 5 + 5 equal 10.
46:38 

46:38 Does it make sense? It returned none
46:41 

46:41 because I didn't return anything. Okay.
46:45 

46:45 Now the test case is fail.
46:48 

46:48 Okay. But let's take a look at the code
46:51 

46:51 result a little bit how to interpret for
46:54 

46:54 the calculator.py. Okay. We have
46:56 

46:56 relevant statement. Okay. Statement here
46:60 

46:60 it means that it doesn't include the
47:01 

47:01 blank lines.
47:03 

47:03 There are three lines that are missed.
47:05 

47:05 Okay, that mean it covers only 73%. And
47:10 

47:10 these are the line numbers that I'm
47:12 

47:12 missing. That means I haven't test it. I
47:15 

47:15 haven't test the line number nine, the
47:18 

47:18 line number 12 and the line number 15
47:21 

47:21 because I haven't come up with the test
47:23 

47:23 as about the subtract, multiply, and the
47:25 

47:25 divide. Right? I only have the add.
47:28 

47:28 That's why it test the add already.
47:30 

47:30 Okay? It test the add already, but I
47:33 

47:33 haven't implemented. Let's do it
47:35 

47:35 together. So let's return what is that?
47:38 

47:38 A plus B. Okay. Now let's say if I
47:42 

47:42 implement it incorrectly.
47:44 

47:44 If I run again, still fail. Oh my
47:47 

47:47 goodness. Okay. My code is wrong. What
47:50 

47:50 about I fix it? Run. There we go. Okay.
47:54 

47:54 My test case test case is passed. All
47:56 

47:56 right. I can run both. Okay. Uh easily.
48:00 

48:00 uh and then
48:03 

48:03 uh two test case test case test case is
48:05 

48:05 passed but it covers only 73%. Right? Uh
48:10 

48:10 that means these uh three methods have
48:14 

48:14 not been test yet. So what I need to do
48:17 

48:17 next is to you know copy and paste
48:21 

48:21 development. Okay. What I am going to do
48:24 

48:24 is to extend the sub track. I want to
48:30 

48:30 test the other function.
48:34 

48:34 All right.
48:36 


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 11 of 13

48:36 No, I should say multiply.
48:41 

48:41 Multiply.
48:44 

48:44 Okay.
48:46 

48:46 The what is that?
48:49 

48:49 Dy.
48:54 

48:54 All right. There we go. We have add, we
48:57 

48:57 have uh subtract. So five minus 5 what
49:01 

49:01 do we expect everyone? Zero.
49:08 

49:08 What about 5 * 5? Okay. 25.
49:15 

49:15 What about
49:17 

49:17 divide? Fiveide by five. It should
49:20 

49:20 return zero. Oh, sorry. Not uh one.
49:23 

49:23 Okay, that's what we expect. Run. There
49:27 

49:27 we go. This is what we learn. Okay, we
49:30 

49:30 test everything. We have the test case
49:32 

49:32 that actually hit every lines of code in
49:35 

49:35 the calculator.py.
49:37 

49:37 Unfortunately,
49:38 

49:38 we haven't implement anything yet.
49:40 

49:40 That's why the code coverage is achieved
49:43 

49:43 100% but the test cases is fail. Okay,
49:46 

49:46 we fail. How many test case do we have?
49:50 

49:50 Five. Okay. And then how many is fail?
49:53 

49:53 Uh three at the moment. All right. Let's
49:56 

49:56 go back to the calculator. I really want
49:58 

49:58 to pass everything. Okay. Otherwise, I
50:01 

50:01 cannot sleep. Yeah. Return a minus b.
50:10 

50:10 Uh multiply. Okay. And the divide.
50:14 

50:14 Okay. Run. Beautiful.
50:18 

50:18 What is that? What's wrong? ah
50:21 

50:21 numerator. Okay, wrong variable name. So
50:24 

50:24 my point when you try to do the
50:27 

50:27 exercise, please make sure you look at
50:30 

50:30 the locks in the run as well. After you
50:33 

50:33 click the run button, you look at the
50:35 

50:35 lock where whether it has any error or
50:38 

50:38 uh everything gets executed properly or
50:41 

50:41 not. Okay, when you when you see 100% it
50:45 

50:45 doesn't mean that
50:47 

50:47 your code is actually executable. Okay,
50:50 

50:50 right now it's wrong.
50:53 

50:53 Uh what is that? Let me see numerator
50:57 

50:57 and divide by the denominator. Okay,
51:00 

51:00 good run. Beautiful. I can sleep
51:03 

51:03 tonight. I have five test cases. Five of
51:07 

51:07 them are executed uh correctly. That
51:10 

51:10 means what does it mean? My functional
51:12 

51:12 uh my functionality of this code is
51:15 

51:15 correct right based on the correct test
51:18 

51:18 cases that I have here. So question to
51:20 

51:20 everyone is it completed? Okay question
51:24 

51:24 to everyone.
51:31 

51:31 Is it all done? Anything missing?
51:34 

51:34 Let's debug together.
51:42 

51:42 What if you divide by zero? What if the
51:45 

51:45 input is uh not numeric? Yep. Yep.
51:49 

51:49 That's right. So if you try to apply the
51:53 

51:53 uh testing principles, right? You
51:55 

51:55 achieve 100% uh uh code cover corre
52:04 

52:04 come up with the other test cases. Okay.
52:07 

52:07 So that's the plan. All right. What
52:10 

52:10 about you try to extend okay the code uh
52:13 

52:13 with the a minus b and what about the
52:16 

52:16 aide by b. Okay. What should you do?
52:19 

52:19 Okay. So once you do it click the mark.
52:22 

52:22 Okay. Button. Yeah. It's going to test
52:26 

52:26 against
52:28 

52:28 my own test cases. Okay. Whether you
52:31 

52:31 actually implement everything correctly
52:33 

52:33 or not. All right. So because this one
52:36 

52:36 it doesn't go crazy. Uh that's why it
52:39 

52:39 passed. But what about if I go
52:43 

52:43 uh what is that? Let's go to the unit
52:45 

52:45 testing Python part one. All right. Does
52:48 

52:48 it have the calculator? Okay. Let's say
52:51 

52:51 if I run okay mark. All right. There we
52:54 

52:54 go. I looks like everything is the same.
52:59 

52:59 Okay. Anyway.
53:01 

53:01 Yeah. So my point uh you try to practice
53:05 

53:05 uh this one by yourself. Okay. Should I
53:08 

53:08 continue with the exercise too? What do
53:10 

53:10 you think everyone?
53:12 

53:12 Should I do it?
53:18 

53:18 Hello.
53:29 

53:29 Okay. No one say anything then. Maybe
53:31 

53:31 I'm going to continue this one. Okay,
53:33 

53:33 just a running example. All right, but I
53:36 

53:36 expect every student should practice the
53:38 

53:38 three parts of the unit test. It becomes
53:41 

53:41 even harder and harder and harder. All
53:44 

53:44 right. Okay. This one based on the what
53:48 

53:48 is that the requirement here it should
53:51 

53:51 return. Okay. True.
53:56 

53:56 What about I'm going to do something
53:58 

53:58 easy. Okay. If the age
54:02 

54:02 help me everyone what should I do? If
54:04 

54:04 the age is between okay uh greater than
54:08 

54:08 18
54:10 

54:10 and age is less than
54:14 

54:14 60 but not greater than 60 years old.
54:18 

54:18 Okay. Then it should return true.
54:23 

54:23 Else
54:26 

54:26 return false. Okay.
54:29 

54:29 run. Okay. What is that? Semicolon.
54:34 

54:34 All right. My code looks correct. Very
54:37 

54:37 simple. Do I have any test cases? No, I
54:41 

54:41 haven't test anything between the line
54:43 

54:43 11 and the line 14. All right. Okay.
54:46 

54:46 Test eligibility. So, what I am going to


## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 12 of 13

54:49 

54:49 do as uh equal.
54:53 

54:53 Okay.
54:56 

54:56 Yep. the first one
54:60 

54:60 I think because uh this is not uh the
55:03 

55:03 class okay I don't need to I need the
55:06 

55:06 function all right so I'll just uh call
55:08 

55:08 this uh function directly okay
55:13 

55:13 so
55:15 

55:15 what should I test everyone can I have a
55:18 

55:18 volunteer
55:20 

55:20 that can talk to
55:26 

55:26 What should I test? The first test case.
55:29 

55:29 Everyone help me. What should I test?
55:37 

55:37 Any superstar?
55:40 

55:40 Okay,
55:43 

55:43 that's all right. So, gym eligibility.
55:46 

55:46 Let's say we start with the 18. What do
55:48 

55:48 we expect from 18? Okay. What do we
55:52 

55:52 expect from 18? So, um
55:55 

55:55 uh what is that? Uh it should return
55:57 

55:57 true. Okay. That's return true. Yeah.
56:01 

56:01 Run.
56:02 

56:02 What is that? Ah
56:11 

56:11 okay. Because I import the gym and then
56:14 

56:14 I need to call gym gym eligibility here.
56:17 

56:17 All right. I have the first test case.
56:20 

56:20 Okay, it is correct. All right. Uh but
56:23 

56:23 the line 14 is missing. Okay, the live
56:26 

56:26 14 that means I haven't test the um the
56:30 

56:30 the other scenarios which is false,
56:34 

56:34 right? Okay, so maybe what about I come
56:37 

56:37 up with another test case test case test
56:38 

56:38 

56:38 

56:38 case test case test case test case test
56:38 case test case test case test case test
56:38 case test case. Okay, test in
56:40 

56:40 eligitility.
56:42 

56:42 Okay, that's another test scenarios. All
56:44 

56:44 right. And then what I'm going to I am
56:47 

56:47 going to do Okay. It should return
56:50 

56:50 false. All right. And then what do we
56:54 

56:54 get? Yep. Okay. I have two test cases. I
56:59 

56:59 actually 100% code coverage. Okay. And
57:02 

57:02 you want to make sure okay whether my
57:06 

57:06 test case it pass the teacher private
57:10 

57:10 test cases or not. Think about the
57:12 

57:12 greater. You want to know whether the
57:14 

57:14 the test cases that you have is actually
57:17 

57:17 good or high quality or not, right? Or
57:19 

57:19 correct or not. Okay. What about let's
57:22 

57:22 pretend I am a student. All right. I
57:24 

57:24 click mark. Okay. Oh my goodness. I got
57:27 

57:27 four point. Okay. I actually pass
57:29 

57:29 everything.
57:32 

57:32 This is super easy. Yep. That's right.
57:35 

57:35 Uh you should test the other uh
57:38 

57:38 scenarios as well. Okay. Very good. You
57:41 

57:41 are correct. Okay. We we should test the
57:43 

57:43 other thing as well. Okay. What about
57:44 

57:44 let's do it together.
57:46 

57:46 Test
57:48 

57:48 invalid inputs. All right. And let's say
57:53 

57:53 minus one. Okay. It should be false.
57:56 

57:56 What about 17 18? What about 60? 60
57:60 

57:60 should be true. Okay. So, what about I
58:03 

58:03 have it here. 60.
58:06 

58:06 What about 61? Okay. 61 should be false.
58:10 

58:10 And thank you so much. Let's take the
58:12 

58:12 input as a character. Okay. Save it. All
58:15 

58:15 right. There we go. Let's try. Ooh.
58:19 

58:19 Okay. Lots of box here. What does it
58:21 

58:21 mean? It means what?
58:24 

58:24 Why? Okay. Because the input I didn't
58:28 

58:28 handle my class, my implementation here
58:31 

58:31 didn't handle the input properly. And
58:34 

58:34 the requirement already expect that
58:37 

58:37 the input should be integer only. All
58:39 

58:39 right. But what happened? I haven't
58:42 

58:42 tested. So what should I do? Okay. I
58:44 

58:44 need to test whether the input is
58:47 

58:47 actually integer or not. Right?
58:50 

58:50 Okay. Otherwise, this test is spell.
58:52 

58:52 Okay. Can someone help me how to
58:54 

58:54 implement this one?
58:57 

58:57 Anyone?
59:00 

59:00 Anyone?
59:03 

59:03 Okay.
59:04 

59:04 Something
59:14 

59:14 anyone?
59:16 

59:16 Yeah. Check type. How? Yep. Yep.
59:21 

59:21 Can you use uh Yeah. So, can someone uh
59:25 

59:25 tell me as well how to check the type?
59:26 

59:26 Okay. I
59:29 

59:29 Why we cannot use the try cache? Okay.
59:32 

59:32 first when you do the try cache might be
59:34 

59:34 possible but it's going to throw the
59:36 

59:36 errors unless the cache block it returns
59:40 

59:40 something else I don't know okay my
59:42 

59:42 point you can do anything as long as it
59:45 

59:45 returns the proper output okay okay how
59:49 

59:49 to check
59:51 

59:51 is that this one it should be what in
59:55 

59:55 like this let's try okay let's try
60:01 

60:01 is numeric really.
60:04 

60:04 Okay. Python how to check P
60:10 

60:10 or type or it should be type.
60:16 

60:16 Yep, that's right. Okay. Okay. So,
60:20 

60:20 basically you want to check the data
60:22 

60:22 type of the input age, right? Whether it
60:25 

60:25 is integer or not otherwise it should be
60:27
