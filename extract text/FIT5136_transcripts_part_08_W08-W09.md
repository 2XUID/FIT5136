# FIT5136 Transcripts Extract - Part 08 of 10

- Category: `transcripts`
- Week range: Week 8 to Week 9
- Token count (`o200k_base`): 28656
- Scope: Week1-Week11 local course files; `Assignment` excluded
- Output file: `FIT5136_transcripts_part_08_W08-W09.md`
- Extraction note: body text is copied/extracted from the listed local files; Markdown headings were added only for source, page, and chunk navigation.

## Sources Covered In This Part

- `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`
- `Week9\Week 9 - Blackbox Testing.txt`

---

## Week 8 | Transcripts

**Source:** `Week8\Week 8 - Test-Driven Development, Unit Testing, Code Coverage.txt`

**Unit:** Transcript chunk 13 of 13

60:27 false. Okay. Yeah. Okay. Very good.
60:30 

60:30 Thank you. Thank you for the robust test
60:33 

60:33 cases. So that's why I can improve my my
60:36 

60:36 code here. Okay, good.
60:41 

60:41 I will not uh do this one. Okay, I hope
60:43 

60:43 everyone can do it by yourself. Okay, I
60:46 

60:46 already show an example on how to do it.
60:49 

60:49 All right, so uh that's all for the
60:51 

60:51 lecture today. Okay, any questions about
60:54 

60:54 the uh uh
60:57 

60:57 uh the testdriven development unit
60:59 

60:59 testing and the code coverage. Okay, so
61:02 

61:02 maybe I should wrap up this one a little
61:03 

61:03 bit. Code coverage. Okay, it only tells
61:06 

61:06 you whether you have enough test to
61:08 

61:08 execute all the lines or not. Okay, or
61:11 

61:11 do you need more test cases to uh reach
61:14 

61:14 the other lines of code? Okay, and there
61:16 

61:16 are different types of the code
61:18 

61:18 coverage. For example, uh function
61:20 

61:20 coverage. How many functions have been
61:22 

61:22 wished by the test cases? How many lines
61:25 

61:25 or statement have been executed by the
61:28 

61:28 test cases? How many branch that have
61:30 

61:30 been executed by the test cases? I'm
61:33 

61:33 going to talk about the branch coverage
61:35 

61:35 in the uh what is that the the the white
61:38 

61:38 box uh sub testic okay lecture the other
61:40 

61:40 two okay the next two yeah and some
61:44 

61:44 other
61:46 

61:46 uh coverage as well could be for example
61:48 

61:48 predicate coverage boolean coverage that
61:50 

61:50 kind of thing mcdc that's in the lecture
61:53 

61:53 uh what's that lecture 10 okay so that's
61:57 

61:57 all for today uh today we have covered
62:01 

62:01 about the unit testing We talk about the
62:04 

62:04 uh uh code coverage how to implement the
62:09 

62:09 unit test in Python. Today I already do
62:12 

62:12 a demo or on the exercise one and the
62:16 

62:16 exercise two. I expect everyone in the
62:20 

62:20 unit to complete
62:22 

62:22 nine of the exercise. Okay. You should
62:25 

62:25 complete in the apply sessions. Okay.
62:28 

62:28 before you proceed to the assessment
62:30 

62:30 form. Okay. Uh otherwise uh it's really
62:35 

62:35 questionable. All right. Okay. That's
62:37 

62:37 all for today. Uh I hope you enjoy and
62:39 

62:39 like the lecture. If you uh happy, okay,
62:43 

62:43 provide a feedback as well. If you want
62:45 

62:45 to suggest anything for improvement,
62:47 

62:47 please let me know. All right. Yep.
62:49 

62:49 That's all for today. Have a good one.
62:51 

62:51 Bye-bye.


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 1 of 17

00:16 Okay. Hi, good afternoon everyone.
00:19 

00:19 Welcome to FIT 5136 and we are on week
00:22 

00:22 nine already. Today we're going to cover
00:24 

00:24 the talk on the topics about uh blackbox
00:27 

00:27 testing. All right. So basically last
00:30 

00:30 week we talked about the unit testing
00:32 

00:32 test coverage and um we just talk about
00:35 

00:35 how to write the test cases and execute
00:38 

00:38 it. Right. But in reality uh sometimes
00:41 

00:41 uh we have let's say if we apply the
00:44 

00:44 testdriven development we haven't start
00:46 

00:46 writing the code and then we're going to
00:49 

00:49 treat the software as a black box right
00:51 

00:51 so there are a bunch of the techniques
00:53 

00:53 based on the given software based on the
00:55 

00:55 given uh requirement specification
00:58 

00:58 uh how should we uh create the test
00:60 

00:60 cases based on that kind of uh
01:02 

01:02 requirement okay so we're going to cover
01:03 

01:03 that kind of topic how can we test a
01:06 

01:06 software without knowing knowing what is
01:09 

01:09 actually inside the code. Okay, that
01:11 

01:11 that's a point.
01:13 

01:13 All right. Um so uh just a brief uh high
01:17 

01:17 level about the software testing.
01:19 

01:19 Basically it is a process of evaluating
01:21 

01:21 or verifying uh whether your software
01:24 

01:24 product or application uh does what it
01:27 

01:27 is supposed to do or not. Okay. So there
01:30 

01:30 is a bunch of the uh software testing
01:32 

01:32 technique. Okay. So the first one if you
01:35 

01:35 look at the figure on the right here.
01:37 

01:37 Okay. Um based on the software testing
01:39 

01:39 taxonomy there are two ways uh that that
01:43 

01:43 you can test the software system. Okay.
01:45 

01:45 First one is the dynamic or the static.
01:48 

01:48 Dynamic the the key point is that you
01:50 

01:50 actually execute the code. Okay. Execute
01:52 

01:52 the test and then see the behavior. All
01:55 

01:55 right. If you want to test the software
01:57 

01:57 statically. Okay. It means that you
01:60 

01:60 actually conduct the code review. So or
02:02 

02:02 or you inspect the code, you read the
02:04 

02:04 code, you don't execute uh anything at
02:06 

02:06 all. Okay, just look at the code itself
02:09 

02:09 and then try to find the bugs. So most
02:11 

02:11 of the technique in the static way uh
02:13 

02:13 you can do code review, code inspection,
02:15 

02:15 that kind of thing. All right, however
02:17 

02:17 the topic of uh today lecture is really
02:20 

02:20 about the dynamic part where we need to
02:23 

02:23 write the test cases and then we going
02:25 

02:25 to execute it that kind of thing. Okay.
02:28 

02:28 However, as I mentioned to you that uh
02:31 

02:31 we can keep create the test cases b
02:34 

02:34 based on the requirement or based on the
02:36 

02:36 code as well. Today we're going to talk
02:38 

02:38 about the blackbox software testing
02:39 

02:39 which is uh really based on the
02:41 

02:41 specification of the requirement and the
02:43 

02:43 next week week uh 10 we're going to
02:46 

02:46 cover the topics about whitebox software
02:48 

02:48 testing. All right where we know uh
02:50 

02:50 where we see the code how many lines are
02:53 

02:53 there and then we want to check whether
02:55 

02:55 we actually cover everything or not.
02:57 

02:57 Okay. Uh so blackbox is really more like
03:01 

03:01 uh system uh testing or the UAT user
03:04 

03:04 acceptant testing right you can you have
03:07 

03:07 the high level requirement you can test
03:08 

03:08 at the system level test at the uh user
03:11 

03:11 acceptant testing level as well like um
03:15 

03:15 think about the calculator. Okay,
03:16 

03:16 calculator should uh have should be able
03:20 

03:20 to do some mathematical uh operations
03:23 

03:23 with uh blah blah blah that kind of
03:24 

03:24 thing and then you come up with the
03:26 

03:26 equation or the formula and then that's
03:29 

03:29 the black box. Okay. You come up with
03:30 

03:30 something and then based on the
03:32 

03:32 requirement okay um
03:36 

03:36 yep so that's the the uh uh software
03:40 

03:40 testing. Okay. And yeah, as I told you
03:43 

03:43 before uh and today we're going to cover
03:46 

03:46 as I told you, we're going to talk about
03:48 

03:48 the uh blackbox software testing. We're
03:50 

03:50 going to talk about the uh uh why do we
03:53 

03:53 need to select the test cases? How do we
03:56 

03:56 come up with the test cases uh so that
03:58 

03:58 it is optimal? How can we um uh what
04:02 

04:02 what is the random testing? What is the
04:05 

04:05 equivalence partitioning? What is the
04:07 

04:07 boundary value analysis? So we're going
04:08 

04:08 to talk about that as well. All right.
04:13 

04:13 Okay. The difference between the white
04:16 

04:16 box and the black box is that when you
04:18 

04:18 do the white box, you actually see the
04:20 

04:20 code inside. This is a if something and
04:24 

04:24 then else something. Okay. Um however,
04:27 

04:27 when you test the black box uh do the
04:29 

04:29 blackbox testing, you actually don't
04:31 

04:31 know what is the code inside. The code
04:33 

04:33 doesn't happen, but you need to come up
04:36 

04:36 with the test cases based on the
04:38 

04:38 requirement. Okay, that's a pros and
04:39 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 2 of 17

04:39 con. All right, that's a pros and con.
04:42 

04:42 It doesn't mean that uh one is better
04:45 

04:45 than the other. Okay. Um so yeah,
04:48 

04:48 backbox as I told you, we going to test
04:50 

04:50 the functionality of the software or
04:52 

04:52 system or application without having
04:55 

04:55 access to the source code at all. We
04:57 

04:57 need you need to think about the
04:58 

04:58 behavior of the application or the
05:01 

05:01 software. Uh what would be the expected
05:03 

05:03 input? What would be the input? Okay,
05:05 

05:05 the test input and what would be the
05:07 

05:07 expected output. All right, let's say
05:09 

05:09 you want to test the addition function
05:11 

05:11 without knowing the return a plus b. You
05:14 

05:14 can actually derive the test cases that
05:17 

05:17 uh 1 + 1 it should equal 2 or 2 + 2 it
05:20 

05:20 should equal four. All right. Okay. The
05:23 

05:23 difference or or why or weighted uh do
05:27 

05:27 the the the pros and the consu uh of the
05:30 

05:30 white box and the back box of testing.
05:32 

05:32 Okay. Let's uh think about this one. Do
05:35 

05:35 we need both or not? Okay. Um let's say
05:39 

05:39 uh this is a requirement from the uh
05:42 

05:42 customer. All right. From the client,
05:44 

05:44 you write the uh specification here.
05:47 

05:47 Let's say you want to build a a
05:49 

05:49 calculator application. All right.
05:52 

05:52 Calculator application. You may uh you
05:54 

05:54 you know that uh it should have the uh
05:57 

05:57 addition function. Okay. Addition
05:59 

05:59 operation you it should have minus.
06:01 

06:01 Okay. It should have uh multiplication
06:04 

06:04 or the division. All right. Or the
06:07 

06:07 division. Okay. Let's say you already
06:09 

06:09 implement. Okay. You already implement
06:12 

06:12 plus and the minus. Okay. You implement
06:15 

06:15 everything. Okay. What what is that?
06:17 

06:17 Sorry. Sorry.
06:19 

06:19 Yeah. Multiplication and the division.
06:22 

06:22 All right.
06:25 

06:25 Okay. Um however,
06:28 

06:28 I actually Okay. This one is not a good
06:31 

06:31 example. Let's say you have uh based on
06:34 

06:34 the requirement you implement plus minus
06:37 

06:37 okay multiplication uh division and then
06:41 

06:41 the last one is the square root. All
06:43 

06:43 right. So when you implement plus minus
06:46 

06:46 okay uh multiplication and the division
06:50 

06:50 right if you do the um uh blackbox
06:54 

06:54 software testing you already know that
06:56 

06:56 there are five features here. However,
06:59 

06:59 the square root is missing, right? So
07:01 

07:01 that's a missing functionality. What do
07:04 

07:04 you actually implement is uh plus minus
07:08 

07:08 multiplication and the division. Okay.
07:10 

07:10 So that's why if you apply the blackbox
07:14 

07:14 software testing, you review the u uh
07:17 

07:17 requirement and then you can come up
07:19 

07:19 with what is a missing functionality.
07:21 

07:21 Okay. But when you implement uh the plus
07:26 

07:26 minus multiplication and the division
07:28 

07:28 when you look into the code right
07:33 

07:33 you may have the um uh what is that some
07:37 

07:37 unexpected functionality let's say you
07:39 

07:39 know that with the division we need to
07:42 

07:42 handle the uh division by zero okay in
07:46 

07:46 mathematics we cannot divide by zero so
07:49 

07:49 this could be the the unexpected
07:53 

07:53 functionality, right? So that's why you
07:55 

07:55 need to implement like let's say if and
07:57 

07:57 else something okay and then if uh the
08:00 

08:00 division is by zero then you need to
08:03 

08:03 throw the errors or uh print a message
08:06 

08:06 that uh the we the our calculator cannot
08:10 

08:10 divide by zero something like that. So
08:12 

08:12 that means okay to identify the missing
08:15 

08:15 functionality you need the blackbox uh
08:17 

08:17 uh software testing technique. If you
08:20 

08:20 want to identify the unexpected behavior
08:23 

08:23 or the unexpected functionality, you
08:26 

08:26 need the white box software testing
08:28 

08:28 technique. Okay. All right.
08:31 

08:31 Uh question is that can we test the
08:35 

08:35 division by zero in the blackbox testing
08:37 

08:37 as well? Yes, definitely. It doesn't
08:40 

08:40 mean that um you need to uh test the
08:45 

08:45 division by uh one approach or another.
08:47 

08:47 Okay, you can do both. But at the end of
08:50 

08:50 the day, it's about uh when you look at
08:54 

08:54 the requirement, this is more like a
08:56 

08:56 requirement coverage. Have we implement
08:58 

08:58 all of the requirements? Have we
08:60 

08:60 implement all of the features or not?
09:02 

09:02 Have we implement all of the
09:04 

09:04 functionalities or not? However, uh for
09:07 

09:07 each of the functionalities, we also
09:09 

09:09 need to think about the uh unexpected
09:12 

09:12 behavior as well. So that's why both of
09:14 

09:14 the uh testing technique, they are
09:17 

09:17 complimentary. No matter what technique
09:19 

09:19 do you use uh whether you use black boss
09:22 

09:22 you use white boss you need to write the
09:24 

09:24 unit test anyway okay so that's the same
09:27 

09:27 output the same artifact it depends on
09:30 

09:30 which phase or which technique you want
09:31 

09:31 to apply in order to come up with that
09:34 

09:34 kind of test cases okay the next
09:37 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 3 of 17

09:37 question is that from the zoom zoom
09:38 

09:38 chart does this imply that blackbox
09:41 

09:41 testing are mostly manual testing uh not
09:44 

09:44 really okay so not really um how can
09:48 

09:48 They say manual testing manual in terms
09:51 

09:51 of what? Okay. Manually created. Yes.
09:54 

09:54 Okay. Manually executed. No. Because
09:58 

09:58 when you use the blackbox software
09:60 

09:60 testing technique, we need to write the
10:02 

10:02 unit test anyway. And then it can be
10:04 

10:04 automatically test run the the just pi
10:06 

10:06 test command and then it will just you
10:08 

10:08 know run the test with uh automatically.
10:11 

10:11 Okay. So it doesn't mean that uh yeah
10:15 

10:15 blackbox testing is actually manual. we
10:17 

10:17 need to manually create it but to
10:19 

10:19 execute it can be automat automatic as
10:22 

10:22 well. Very good very good question.
10:25 

10:25 Thank you so much. All right. Uh so just
10:28 

10:28 want to recall a little bit again what
10:31 

10:31 exactly is a test case? What are the
10:33 

10:33 components? Okay. Uh
10:36 

10:36 the original um the uh fundamentally oh
10:39 

10:39 sorry okay fundamentally what do you
10:42 

10:42 really need is the test input. Okay. and
10:46 

10:46 the test oracco is the expected output.
10:49 

10:49 All right, this is the two two uh key
10:53 

10:53 component as part of the unit test. If
10:56 

10:56 you remember if you assert uh you know
10:59 

10:59 assert let's say assert equal you want
11:02 

11:02 to uh
11:05 

11:05 assert whether the something okay
11:08 

11:08 expected output uh no sorry the actual
11:11 

11:11 output is the same as the expected
11:14 

11:14 output or not okay that that's uh the
11:17 

11:17 assertion function all right in Python.
11:20 

11:20 So if you don't know what is the uh test
11:22 

11:22 assertion, go back to the uh previous
11:25 

11:25 lecture immediately. All right.
11:28 

11:28 Okay. Um next. All right. Okay. Blackbox
11:33 

11:33 uh testing approach. Uh there are a
11:35 

11:35 bunch of the approaches. Okay. The first
11:37 

11:37 one is the exploratory testing. It is
11:40 

11:40 manual. It's not systematic at all. Uh
11:43 

11:43 it doesn't mean that you're going to
11:44 

11:44 create the test cases that's most
11:47 

11:47 efficient and most effective. Okay. So
11:49 

11:49 this is just like the basic approach
11:52 

11:52 using exploratory testing you can find
11:55 

11:55 defect as well it requires the domain
11:57 

11:57 knowledge okay to come up with this uh
12:00 

12:00 uh test cases okay uh but it's not
12:03 

12:03 systematic the next question how can we
12:06 

12:06 make it more systematic right okay no no
12:09 

12:09 okay okay not yet okay the slide after
12:11 

12:11 this one okay so let's do some uh
12:13 

12:13 activity together let's uh let's say we
12:16 

12:16 want to test a summation function right
12:18 

12:18 the problem is that uh uh the problem
12:21 

12:21 for this one we want to test a summation
12:23 

12:23 function that takes uh two integers. So
12:26 

12:26 let's say if we may uh implement uh
12:29 

12:29 define a function sum uh that takes to
12:31 

12:31 uh integer a and integer b. All right.
12:35 

12:35 Uh, easy. Okay. You may think that yeah,
12:38 

12:38 the expected input could be that, you
12:41 

12:41 know, 1 + 1 = 2. Uh, 0 + 0 = 0. 2 + 3 =
12:47 

12:47 5 - 1 + -1= -2. Right? When you come up
12:52 

12:52 with this kind of test cases, we call
12:55 

12:55 exploratory testing. Okay? we didn't
12:57 

12:57 apply the systematic
13:00 

13:00 or or domain knowledge or which values
13:04 

13:04 that we should really test it or someone
13:07 

13:07 or some student may come up with another
13:09 

13:09 test case right like 10 + 10 equal 20 uh
13:12 

13:12 20 + 23 equ= 40 and then because the
13:16 

13:16 integer range okay the the space of the
13:19 

13:19 integer
13:21 

13:21 uh is the two to the 32 okay that means
13:25 

13:25 the numbers of the possible test input
13:27 

13:27 with this uh summation function here
13:29 

13:29 could be like two to the power of the 64
13:32 

13:32 and that's like
13:34 

13:34 over billion over like I don't know the
13:37 

13:37 number here okay 10 to the power power
13:39 

13:39 of the 54 that's like you know there are
13:42 

13:42 54 of the zero here okay that's a
13:44 

13:44 possible test input and then because of
13:47 

13:47 the uh large input space all right
13:50 

13:50 because of the last large input space uh
13:53 

13:53 in real world we cannot test like such
13:55 

13:55 kind of billion test cases right because
13:58 

13:58 uh we have limited budget we need to
14:00 

14:00 release the the software let's say this
14:03 

14:03 calculator application tomorrow all
14:05 

14:05 right then many of the test cases are
14:08 

14:08 really redundant okay they are come they
14:11 

14:11 are falling into the same scenario
14:12 

14:12 that's a positive range then why do we
14:15 

14:15 need everything so that's why we need to
14:18 

14:18 learn uh the the the more uh systematic
14:22 

14:22 technique to create the um uh test cases
14:26 

14:26 Okay. So let's suppose that we what is
14:29 

14:29 that dispect okay include 20 inputs uh
14:33 

14:33 each with four possible values then it
14:35 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 4 of 17

14:35 will be four out of four to the power of
14:38 

14:38 the 20 uh possible test cases already.
14:41 

14:41 Let's say each test case takes 30
14:44 

14:44 seconds to run. Basically we take like
14:46 

14:46 uh more than 1 million years. Okay. So
14:49 

14:49 in reality as I mentioned to you uh it's
14:52 

14:52 not feasible to test all the test cases.
14:55 

14:55 We cannot run exhaustively test. Okay,
14:57 

14:57 we cannot do it because due to the time
14:59 

14:59 and the resource constraint. Then when
15:02 

15:02 we say effective test cases, it means we
15:05 

15:05 need to run the smallest numbers of the
15:08 

15:08 test cases that achieve the highest code
15:11 

15:11 coverage. Okay. Okay. So that's we call
15:15 

15:15 effective. We don't want redundant test
15:18 

15:18 cases at all. All right. So uh there are
15:22 

15:22 different uh ways to decide the test
15:24 

15:24 cases and then we will cover a few of
15:27 

15:27 them today. Okay. Random testing you
15:29 

15:29 know uh or people call fasting. Okay.
15:33 

15:33 Fing is another technique to generate
15:36 

15:36 randomly generate the test input. Okay.
15:38 

15:38 Uh this is the the idea when we don't
15:42 

15:42 know we uh like the goal of the fussing
15:46 

15:46 is that we want to test the
15:50 

15:50 randomly generate the input test input
15:53 

15:53 and test it until it crash. All right.
15:56 

15:56 Whenever the software crash that's the
15:58 

15:58 bug that's the goal of the fussy. Okay.
16:00 

16:00 But it is quite advanced. It is uh quite
16:03 

16:03 useful in the uh security testing. we
16:06 

16:06 will not cover uh in this lecture today.
16:08 

16:08 Okay, I just mentioned it. All right,
16:10 

16:10 but today we're gonna talk about the
16:13 

16:13 equivalence uh partitioning testing.
16:15 

16:15 Okay, that's the first technique that I
16:17 

16:17 really want or proudly uh present uh to
16:20 

16:20 every uh every student here.
16:24 

16:24 Okay. All right. So, let's read this one
16:26 

16:26 together. Equivalence partitioning
16:29 

16:29 testing is okay. is a blackbox testing
16:32 

16:32 technique used to design the test cases
16:35 

16:35 by dividing the input domain into the
16:38 

16:38 valid and the invalid equivalence
16:41 

16:41 disjoint classes or partitions and then
16:44 

16:44 you select the uh representative values
16:47 

16:47 from each class or partition to create
16:50 

16:50 the test cases. Okay. So again okay I'm
16:54 

16:54 going to repeat again the first step you
16:57 

16:57 divide the input domain or the range
16:59 

16:59 into the valid equivalence okay valid
17:03 

17:03 invalid classes and then for each of the
17:06 

17:06 class or the chunk you come up with the
17:09 

17:09 representative test cases okay let's do
17:12 

17:12 it okay let's do it together all right
17:15 

17:15 gym
17:17 

17:17 you guys are so familiar with the gym
17:18 

17:18 eligibility okay so the requirement here
17:22 

17:22 is that uh it should return true if a
17:26 

17:26 percentage which which takes the integer
17:29 

17:29 okay is between 18 to 65 otherwise false
17:33 

17:33 okay that's the uh uh 18 to 65 inclusive
17:36 

17:36 number all right the first step that uh
17:39 

17:39 I would need to do is to draw the range
17:43 

17:43 all right I think I have did this kind
17:45 

17:45 of thing before okay into an equivalence
17:48 

17:48 or into the classes
17:51 

17:51 So the the range here is that with the
17:54 

17:54 age okay so we're going to focus on the
17:57 

17:57 six uh 18 to 65 based on the requirement
18:01 

18:01 it should return true all right
18:03 

18:03 otherwise false okay false
18:07 

18:07 with my domain knowledge is that the uh
18:11 

18:11 the age cannot be lower than zero okay
18:14 

18:14 that means how many classes that we
18:16 

18:16 going to have here four okay the first
18:18 

18:18 one here two okay three okay three
18:22 

18:22 partition and the four partition and
18:25 

18:25 then for each of the partition you come
18:27 

18:27 up with okay select the representative
18:30 

18:30 values that fall into the range here
18:33 

18:33 okay so the first thing I'm going to
18:35 

18:35 come up with the number that means
18:37 

18:37 anything that is less than uh zero so I
18:40 

18:40 just say five oh sorry minus five which
18:43 

18:43 should return false okay that's a false
18:46 

18:46 yeah return false and then I describe
18:49 

18:49 What is the test scenarios here? Uh is I
18:54 

18:54 test come up with this test case because
18:56 

18:56 the age cannot be negative. Okay, you
18:58 

18:58 need to justify
18:60 

18:60 uh the age uh and then anything any
19:03 

19:03 value between 0 to 18 then I just
19:05 

19:05 randomly choose 10. Okay, and so far and
19:09 

19:09 so forth. All right, you get the idea.
19:12 

19:12 Okay, repeat again. Equivalence
19:14 

19:14 partitioning testing you uh come up with
19:17 

19:17 the range okay of the input domain split
19:20 

19:20 into the partition and then randomly se
19:24 

19:24 select the um uh representative test
19:27 

19:27 case. Okay. All right. Any questions so
19:30 

19:30 far everyone.
19:42 

19:42 It sounds like boundary testing but it's
19:45 

19:45 not boundary yet. Okay. This is just one
19:48 

19:48 step before the boundary value uh
19:50 

19:50 analysis. Okay. Okay. Let's uh we would
19:55 

19:55 another question we would assume the
19:57 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 5 of 17

19:57 input is valid in type. Uh not really we
20:01 

20:01 cannot assume. Okay. So with this
20:03 

20:03 technique to come up with that a robust
20:06 

20:06 uh test suite you need to apply
20:08 

20:08 different techniques uh together. Okay.
20:10 

20:10 like this one, we only focus on the um
20:13 

20:13 uh positive uh uh how can I say positive
20:18 

20:18 test cases where we only consider assume
20:20 

20:20 that the input is the integer. But if
20:23 

20:23 you uh think about uh the the two last
20:28 

20:28 week lecture, we talked about the
20:30 

20:30 negative uh scenarios, right? So ideally
20:33 

20:33 you should uh test come up with the test
20:36 

20:36 cases with the other negative scenarios
20:38 

20:38 as well. for example, uh string input,
20:41 

20:41 you know, or a uh uh infinity number, I
20:46 

20:46 don't know, or the emoji, that kind of
20:48 

20:48 thing, or object, you know. So, you you
20:51 

20:51 can test it, right? Okay. Uh there's no
20:54 

20:54 harm at all. So test as much as possible
20:57 

20:57 to make sure that uh your uh software
21:01 

21:01 system or the application is actually uh
21:04 

21:04 robust. Okay. To the uh weird behaviors
21:08 

21:08 here or unusual input. Okay. Yep.
21:13 

21:13 Yep. All right. Yep. Next. Okay. David
21:16 

21:16 Jones discount campaign. Let's say uh
21:20 

21:20 the spec here is that it should return
21:22 

21:22 discount 5%. Okay. if purchase over 100
21:26 

21:26 or uh 10% if purchase over 200 or 20% if
21:31 

21:31 purchase over 500 or zero otherwise.
21:34 

21:34 Okay. Right now I'm going to come up
21:36 

21:36 with the test cases without what without
21:39 

21:39 knowing how to implement the code at
21:41 

21:41 all. I didn't do uh implement anything.
21:44 

21:44 Okay. But I can come up with the test
21:46 

21:46 cases. Yeah. But that means the spec
21:49 

21:49 should be very clear. Okay. So the input
21:52 

21:52 domain is the purchase amount right okay
21:55 

21:55 and then based on the spec here we want
21:57 

21:57 to say that okay what is that return 5%
22:00 

22:00 if purchase over uh 100 but between 200
22:04 

22:04 so it return 5% here that's the first
22:07 

22:07 partition
22:08 

22:08 uh 10% if over 200 okay then what is
22:14 

22:14 that so here it should be 10% all right
22:18 

22:18 uh or 20% okay if purchase over uh 500.
22:23 

22:23 Okay. So that's a 20%.
22:25 

22:25 Or 0% otherwise. Okay. Yeah. So with
22:30 

22:30 this one I know that the input domain is
22:33 

22:33 the purchase amount. I create the
22:36 

22:36 partition or the classes here. So I have
22:40 

22:40 how many classes? One. Okay. Two. Three.
22:44 

22:44 Four. Okay. All right. or the input
22:48 

22:48 amount should not be less than zero as
22:50 

22:50 well. So I should have another one.
22:52 

22:52 Okay, let's say one here. Okay. So in
22:54 

22:54 total there will be uh five okay five uh
22:58 

22:58 partition okay so for each of the
23:01 

23:01 partition then I just uh randomly you
23:04 

23:04 know select the the values okay to
23:07 

23:07 represent that class okay it's like you
23:09 

23:09 come up with the test scenarios but with
23:12 

23:12 with this kind of equivalence
23:14 

23:14 partitioning uh testing okay it helps
23:16 

23:16 you define how many possible uh test
23:20 

23:20 scenarios that it should be all right
23:22 

23:22 based on this uh uh specification. So
23:26 

23:26 these are the the test scenarios. You
23:28 

23:28 know, you you just describe and then you
23:30 

23:30 just come up with the test cases and
23:32 

23:32 then there we go. You get you have like
23:34 

23:34 at least uh five test cases that you
23:37 

23:37 should test. Okay. For this spec. Okay.
23:40 

23:40 Yeah. Any questions yet with this one?
23:45 

23:45 I hope not. Yeah. Okay. Let's move on
23:47 

23:47 now. Next one. Okay. No one really want
23:50 

23:50 to get sick. Okay. So we're going to
23:52 

23:52 build a a ter therm thermometer
23:56 

23:56 uh you know to check uh your temperature
23:58 

23:58 whether you catch a code or not. Okay.
24:01 

24:01 And the the temp function. Okay. Again
24:04 

24:04 this is just only the specification.
24:07 

24:07 We don't have any code here. All right.
24:10 

24:10 But the so the first step is that what
24:14 

24:14 is the input domain? That's the
24:16 

24:16 temperature temp. Okay. And then what is
24:19 

24:19 the range or the partition here we have
24:22 

24:22 36.5
24:24 

24:24 we have 37.5
24:28 

24:28 so anything below okay below 36.5 it
24:33 

24:33 should be blue
24:35 

24:35 between is a yellow and then red here
24:39 

24:39 all right so once you come up with the
24:41 

24:41 partition again you just uh define the
24:44 

24:44 test scenarios you have three scenarios
24:46 

24:46 that you should test And then you just
24:48 

24:48 come up with the test scenarios and come
24:51 

24:51 up with the test cases. Okay. Easy. All
24:53 

24:53 right.
24:56 

24:56 Yeah.
24:58 

24:58 Okay. This one is hard. Leap year. Does
25:01 

25:01 anyone know lip year? Okay.
25:04 

25:04 Leap year. Okay. Is uh the definition
25:08 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 6 of 17

25:08 here is that each leap year has uh 366
25:12 

25:12 days. Okay. Instead of 365.
25:16 

25:16 Okay. Normally one year we have 365
25:19 

25:19 days. Okay. Only the lead year that has
25:22 

25:22 366
25:23 

25:23 and by extending Feb to 29 days. Okay.
25:27 

25:27 Rather than the common 28 days that's
25:30 

25:30 the common definitions of the leap year.
25:32 

25:32 All right. So based on the specification
25:35 

25:35 to know whether this is a lip leap year
25:38 

25:38 or not. Okay. We're going to create this
25:40 

25:40 kind of function with this function. All
25:43 

25:43 right. Leap year uh is uh uh will return
25:47 

25:47 true if it is divisible by four. Okay.
25:52 

25:52 Unless it is a century or divisible by
25:55 

25:55 100. Okay. For any century years or
25:58 

25:58 divisible by 100. They are live years
26:01 

26:01 only if they are divisible by 400
26:04 

26:04 otherwise false. Okay. All right.
26:08 

26:08 The definition here is really difficult.
26:10 

26:10 Okay. It's a bit complicated but let's
26:12 

26:12 break it down together. All right, let's
26:15 

26:15 test your domain knowledge. So what we
26:18 

26:18 are going to do is to test the what do
26:21 

26:21 the exploratory testing because right
26:23 

26:23 now the the spec here is too complicated
26:27 

26:27 right how can we break down or test uh
26:30 

26:30 systematically really difficult all
26:33 

26:33 right let's uh explore something
26:35 

26:35 together test your your thinking so if
26:38 

26:38 we think about whether the 2000 is a
26:42 

26:42 leap year or not okay this one is
26:45 

26:45 considered as lip year because it is
26:48 

26:48 divisible by 400. First of all, it is
26:52 

26:52 what is that? Okay,
26:58 

26:58 lip year return true if it is divisible
27:02 

27:02 by four. Okay, otherwise it's not leap
27:05 

27:05 year. Okay,
27:07 

27:07 but if it is a century years, okay, they
27:10 

27:10 are leap years only if they are
27:12 

27:12 divisible by 400. So that's uh this
27:15 

27:15 space. Okay. So that's why this one fall
27:18 

27:18 into this uh sentence here. All right.
27:21 

27:21 What about 1900? 1900 is it divisible by
27:26 

27:26 four? Yes, it is divisible by four.
27:29 

27:29 Okay. And also by 100 as well. Am I
27:33 

27:33 right? 1900. That's divisible by 100.
27:37 

27:37 But this one is not divisible by 400.
27:40 

27:40 Okay. So this one is false. All right.
27:43 

27:43 So it it is not leap year. Make sense?
27:46 

27:46 Okay.
27:48 

27:48 Next one is lip year or not? 1964 it is
27:53 

27:53 leap year because it is divisible by
27:56 

27:56 four. Okay. 2004 it is lip year because
27:59 

27:59 it is divisible by four. Is lip year or
28:02 

28:02 not? 1965 is not. It's not at all. Okay.
28:06 

28:06 Because it's not divisible by four.
28:08 

28:08 Okay. Yeah.
28:10 

28:10 2023 is it lip year or not? It's not
28:14 

28:14 divisible by four. No, it's not at all.
28:16 

28:16 Okay. Question to everyone. 2026 is it
28:20 

28:20 lip year or not? Everyone give me the
28:22 

28:22 answer in the zoom chat. Yeah.
28:26 

28:26 And why? Yeah. Please. Yeah.
28:30 

28:30 Is it leap year or not? No. Okay. Why?
28:34 

28:34 Because it's not divisible by four.
28:36 

28:36 Okay. All right. What about 2028? Is it
28:39 

28:39 leap year or not?
28:46 

28:46 What about 2028?
28:48 

28:48 Yes. Okay. Yeah.
28:51 

28:51 All right. Good. Good. Very good. Okay.
28:55 

28:55 So, everyone have a clear understanding.
28:57 

28:57 Sometimes we can use the domain uh use
29:00 

29:00 exploratory testing to uh gain a better
29:04 

29:04 understanding of the domain knowledge
29:06 

29:06 here. All right. Everyone understand
29:08 

29:08 what is a lipia? Now
29:11 

29:11 because uh we don't know how to test.
29:13 

29:13 Okay, but let's uh you know cheat a
29:16 

29:16 little bit. Let's write some pseudo code
29:17 

29:17 here.
29:20 

29:20 Okay. If we write a pseudo course and
29:22 

29:22 then you will see the classes. Okay.
29:25 

29:25 Yeah. So first of all if it is divisible
29:29 

29:29 by four but if not divisible by 100 it
29:34 

29:34 will be true. Okay. Otherwise it should
29:37 

29:37 be divisible by 400 then it should
29:39 

29:39 return true otherwise false otherwise
29:41 

29:41 okay false okay question to everyone how
29:45 

29:45 many classes here okay can someone help
29:49 

29:49 me how many classes
29:53 

29:53 how many possible classes that we should
29:55 

29:55 test Yeah,
30:09 

30:09 in the Zoom chat here.
30:19 

30:19 Anyone? No one. Okay. All right.
30:24 

30:24 Okay. So at least okay if we think about
30:27 

30:27 uh or use the equivalence uh classes
30:30 

30:30 then it should be uh four classes for
30:32 

30:32 now. Okay, first one is here. Okay,
30:35 

30:35 second one is here. Third one is here.
30:39 

30:39 Okay, and the fourth one is here. Okay,
30:43 

30:43 so once you know the scenarios, right,
30:46 

30:46 that uh there are four classes that we
30:49 

30:49 should test. Okay, the first one, what
30:51 

30:51 is that? Okay, that's the the condition
30:54 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 7 of 17

30:54 here. Divisible by four but not
30:57 

30:57 divisible by 100 and then it is
30:59 

30:59 considered as liar. Okay, next one.
31:02 

31:02 divisible by four uh and then if
31:06 

31:06 divisible by 400 as well. Okay. Yeah.
31:10 

31:10 And because of else because of else
31:12 

31:12 here, right? So it is divisible by four
31:15 

31:15 by 100 and 400 as well. We consider as
31:19 

31:19 leap year otherwise not leap year. Okay,
31:21 

31:21 that's a false here. Okay. And that's
31:24 

31:24 the last scenarios. Okay. Not divisible
31:26 

31:26 by four then we're going to consider as
31:29 

31:29 the non-leth year. Okay. Basically, how
31:31 

31:31 many test cases do we have?
31:33 

31:33 Realistically, four. Do we need
31:35 

31:35 everything in the previous slide? Okay.
31:38 

31:38 No. All right. Let's uh take a look at
31:40 

31:40 this one, right? Whether we see four
31:43 

31:43 unique scenarios or not to reduce the
31:47 

31:47 the redundant uh test cases as much as
31:50 

31:50 possible. Okay. So, we have the first
31:53 

31:53 one. Yes. Okay. Number one, number two,
31:56 

31:56 number three. This one is redundant.
31:58 

31:58 This is number four. And this one is
32:00 

32:00 redundant magic. Okay. Looks like
32:03 

32:03 exploratory testing. We can come up with
32:05 

32:05 lots of test cases and then you can
32:07 

32:07 reduce it to you know to be what? To be
32:10 

32:10 four scenarios. Okay.
32:13 

32:13 Yeah. Okay. Magic. That's a magic. Okay.
32:16 

32:16 All right. But if we look at the four
32:19 

32:19 scenarios here, is it enough? Right.
32:22 

32:22 Okay. Let's take a look. Probably. Okay.
32:24 

32:24 Once we have the scenarios then you
32:27 

32:27 derive the test cases implement the
32:29 

32:29 asset equal that kind of thing in
32:31 

32:31 Python. Okay. All done. But is it
32:33 

32:33 enough? No, not yet. Okay. There are
32:37 

32:37 other classes as well. For example, uh
32:40 

32:40 it should include some examples of the
32:42 

32:42 invalid input, right? Like uh negative
32:45 

32:45 year. Yeah, the near the year cannot be
32:47 

32:47 negative because uh the year here we
32:50 

32:50 focus on the four digits number. Okay.
32:53 

32:53 then that means we should not take the
32:55 

32:55 five digits uh integer at all. Right? If
32:59 

32:59 the year is 10,000 then yeah we will not
33:02 

33:02 take that if the year is the non-numeric
33:05 

33:05 numbers. Okay. We or alphabetical
33:08 

33:08 characters. Okay. So uh it should return
33:10 

33:10 false or return something else. All
33:12 

33:12 right. Okay. Make sense everyone? Yeah.
33:18 

33:18 Okay. In summary, you know, equivalence
33:21 

33:21 partition testing uh can be used to
33:24 

33:24 reduce a very large numbers of the test
33:26 

33:26 cases into a manageable chunks. You
33:29 

33:29 create the partition. Okay, like with
33:32 

33:32 the liar, that's really complex. When
33:34 

33:34 you write the pseudo code, you may see
33:36 

33:36 that okay, there are potential four
33:38 

33:38 classes and then that's why you need
33:40 

33:40 only four test test cases. Okay, we
33:43 

33:43 don't need like six, seven, eight or 10
33:45 

33:45 at all. Right? And then sometimes you
33:48 

33:48 should consider the invalid input
33:50 

33:50 classes as well or the negative
33:52 

33:52 scenarios right whether if the input is
33:55 

33:55 something else let's say boolean value
33:56 

33:56 true false that kind of thing. All
33:58 

33:58 right. Uh that's all. That's all. Okay.
34:02 

34:02 The next step I'm going to teach you
34:04 

34:04 about the uh boundary value analysis.
34:08 

34:08 Okay.
34:10 

34:10 Uh what happened is that uh some study
34:15 

34:15 found that most of the box are found
34:17 

34:17 around the conditions of the boundaries.
34:20 

34:20 Okay. uh because uh if I put uh less
34:23 

34:23 than or greater than without the equal
34:26 

34:26 the implementation is already wrong.
34:29 

34:29 Okay. Uh that's why uh we will learn
34:32 

34:32 about the boundary value analysis which
34:34 

34:34 is more effective than the equivalence
34:36 

34:36 of partitioning testing. All right.
34:38 

34:38 Okay. Let's take a look. Okay. There are
34:40 

34:40 some terminologies on point, off point,
34:42 

34:42 input, outpoint whatsoever. All right.
34:45 

34:45 Let's take a look at the the real um uh
34:49 

34:49 example and then you will understand
34:52 

34:52 much better. Okay, let's say uh what is
34:55 

34:55 this uh requirement here? We want to add
34:57 

34:57 a shipping cost if the price is less
35:00 

35:00 than or equal 100. All right. Yeah, you
35:04 

35:04 buy uh too little. Okay, we need to add
35:08 

35:08 the shipping cost on tops of the total
35:10 

35:10 price. Otherwise, uh I'm going to we uh
35:13 

35:13 the the shop owner doesn't want to cover
35:16 

35:16 the shipping cost at all. All right. So,
35:19 

35:19 what is the condition here? That means
35:21 

35:21 if the program uh the condition used in
35:23 

35:23 the if statement here is that x is less
35:27 

35:27 than or equal 100. All right. So, the on
35:30 

35:30 point that we are talking about here is
35:32 

35:32 called 100. By the definition on point
35:35 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 8 of 17

35:35 is 100. Okay. Which is the value in the
35:39 

35:39 condition. All right.
35:41 

35:41 And the on point makes the condition
35:44 

35:44 true. Okay. Yeah. Because uh if anything
35:47 

35:47 less than or equal 100 then it will be
35:50 

35:50 true otherwise false. Okay. So that
35:54 

35:54 means what we should test if you draw
35:56 

35:56 the line again. Okay. Inpoint means
35:59 

35:59 that's a valid scenarios the the
36:01 

36:01 positive scenarios right that return
36:04 

36:04 true otherwise return false. Okay. And
36:07 

36:07 then on point is the value at the
36:09 

36:09 condition. Okay, that's the value at the
36:11 

36:11 condition with because the the the spec
36:14 

36:14 here say that 100 is the condition. It
36:17 

36:17 should below or equal 100. Then that's
36:21 

36:21 the onpoint value. And then what you
36:24 

36:24 really want to test is the test the
36:26 

36:26 boundary value the values that surround
36:30 

36:30 the onpoint values. Okay. So what you
36:33 

36:33 really want to test here should be for
36:34 

36:34 example 99 101 102 that kind of thing.
36:40 

36:40 All right. So this is what you really
36:42 

36:42 want to test. Okay. Not like something
36:45 

36:45 else. Okay. Not like 50. Okay. So we
36:47 

36:47 will not come up with the test case as
36:49 

36:49 random. Okay. That's why we really want
36:52 

36:52 to teach you this one.
36:54 

36:54 Okay. Yep. And what if what if what if I
36:60 

36:60 change the uh I change the uh condition
37:05 

37:05 to just uh less than 100 without the
37:09 

37:09 equal. All right. Yeah. Now the on point
37:13 

37:13 is still the same because the on point
37:15 

37:15 is the values of the condition. But the
37:18 

37:18 difference is the the input here and the
37:22 

37:22 outpoint. Inpoint means the valid uh
37:25 

37:25 number which will return true and the
37:28 

37:28 outpoint will return false. All right.
37:31 

37:31 With this one, okay, you want to say
37:33 

37:33 that the on point is 100 and again we
37:36 

37:36 want to test the boundary value, right?
37:38 

37:38 Sometime we just uh missing the equal
37:41 

37:41 here. Yeah. So you want to test the 99,
37:44 

37:44 you want to test the 101 to make sure
37:46 

37:46 that it returns the values properly.
37:49 

37:49 Okay. Whether it is true or false,
37:51 

37:51 right?
37:52 

37:52 Okay. Yeah.
37:55 

37:55 Now let's say that okay if we focus on
37:59 

37:59 the less than 100. Okay. This is what I
38:01 

38:01 told you already that we should we
38:04 

38:04 should focus on the battery values.
38:06 

38:06 Okay. Uh that means uh we want to test
38:10 

38:10 uh what is that the the battery value
38:13 

38:13 around 100. Okay. So 99 it should return
38:17 

38:17 true. 101 it should return what is that?
38:20 

38:20 False. Right. And because of uh this one
38:24 

38:24 less than 100, this one should also
38:27 

38:27 return false as well. Okay. Yep. So,
38:34 

38:34 make sense. Okay. Make sense? Yeah.
38:38 

38:38 This slide.
38:42 

38:42 I think this one it should be false.
38:44 

38:44 Okay.
38:56 

38:56 Yep. Okay. So if you look at the range,
38:60 

38:60 all right, just uh clarify this one
39:02 

39:02 again. If you look at the range, the
39:04 

39:04 onpoint value is 100. And because of the
39:08 

39:08 requirement, we want to say that
39:10 

39:10 anything uh beyond 100 will return
39:14 

39:14 false. That's a off point. And the on
39:16 

39:16 point is here. All right. uh that will
39:19 

39:19 return true. Okay. So the first step
39:21 

39:21 that you really want to do is to find
39:23 

39:23 the maximum values that make the
39:25 

39:25 condition true. Okay. What would it be?
39:28 

39:28 That's a 99. Okay. Uh that makes the
39:30 

39:30 condition true. And then if you really
39:33 

39:33 want to test uh uh oh okay
39:39 

39:39 but if you change the the x uh less than
39:42 

39:42 or equal 100 here then yeah. Okay. So
39:45 

39:45 that's the maximum. Okay.
39:51 

39:51 Yeah. So that's the maximum value. So
39:54 

39:54 let's say if you want to change the
39:56 

39:56 condition to x uh less than is less than
39:59 

39:59 or equal 100 then what do we really want
40:02 

40:02 to test? Uh the maximum values that will
40:05 

40:05 make the condition false will become uh
40:08 

40:08 uh that the maximum values that make the
40:10 

40:10 condition true will become 100. Okay.
40:14 

40:14 Yeah.
40:16 

40:16 All right. Cool.
40:19 

40:19 Next one. Okay. We want to test okay uh
40:22 

40:22 group allocation which uh that means we
40:25 

40:25 want to test uh whether this group is
40:28 

40:28 valid or not. Right? That's a function.
40:30 

40:30 Is group valid? Return accept if the
40:32 

40:32 minimum numbers of the student is equal
40:35 

40:35 three otherwise uh reject. Okay. So what
40:38 

40:38 should we test here? The boundary value
40:41 

40:41 is three. That's a value of the
40:43 

40:43 condition. Uh we want to test the system
40:45 

40:45 with the two student. that's below the
40:47 

40:47 limit, three student on the limit and
40:50 

40:50 the four student above the limit. So
40:52 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 9 of 17

40:52 these are the right uh three uh boundary
40:56 

40:56 values that we should test. Then once
40:58 

40:58 you come up with the test scenarios then
41:00 

41:00 you create the test cases. Okay. Is the
41:03 

41:03 group valid or not? Uh the two student
41:07 

41:07 reject three accept four accept that
41:09 

41:09 kind of thing. Okay.
41:12 

41:12 Uh next uh example
41:16 

41:16 monach letter grade. Okay, monach letter
41:18 

41:18 grade. So uh let's say we want to come
41:22 

41:22 up with a function. All right, to
41:24 

41:24 convert the mark into the letter grade.
41:27 

41:27 That means uh based on your domain
41:30 

41:30 knowledge, we know that uh the mark
41:33 

41:33 range is range between 0 to 100. Okay,
41:36 

41:36 it cannot be negative and it cannot be
41:38 

41:38 like 100 and one as well. All right,
41:41 

41:41 this is what you know. Okay, and the
41:44 

41:44 output will be the letter grade. Okay,
41:46 

41:46 so if I come up with the partition,
41:48 

41:48 let's say if I, you know, apply both
41:51 

41:51 techniques together, equivalence
41:52 

41:52 partition testing and the boundary value
41:55 

41:55 analysis, right? So basically there are
41:57 

41:57 five partitions here. Make sense? Okay,
42:01 

42:01 we have partition N uh to partition HD
42:05 

42:05 and then what do you really want to test
42:07 

42:07 is the boundary values around that
42:10 

42:10 partition. Okay, because you know that
42:13 

42:13 uh the the the boundary value is 0 49 50
42:18 

42:18 59 60 69 70 79 80 and 100. What I would
42:24 

42:24 test okay is to test around this number.
42:27 

42:27 All right. For example, min -1 zero. And
42:31 

42:31 then I would test one as well. 48 49 50
42:36 

42:36 51. Okay. 58.
42:40 

42:40 Uh and then because we're going to test
42:42 

42:42 59 anyway. 60 61. Okay. 68. Uh 70 71. Uh
42:49 

42:49 78.
42:51 

42:51 Uh 81. Yeah. And the 99. And I would
42:56 

42:56 test 10 and one as well. Okay, that will
42:59 

42:59 cover all of the bary values of uh the
43:02 

43:02 decision point. Okay, make sense
43:04 

43:04 everyone? Do you have any questions
43:06 

43:06 about the monach letter grid?
43:14 

43:14 Any questions? Yeah.
43:17 

43:17 If not, yeah, let's move on.
43:21 

43:21 Looks like today we're going to have
43:22 

43:22 like lots of lots of examples and I hope
43:25 

43:25 that everyone will enjoy and have a
43:27 

43:27 better understanding or deep
43:29 

43:29 understanding of the backbox software
43:31 

43:31 testing. Okay. Um example eight. Okay.
43:35 

43:35 Now we're going to design a game. Let's
43:37 

43:37 say we have a game uh and the logic rule
43:41 

43:41 here is that given the score of a player
43:45 

43:45 and it number of uh remaining lives okay
43:48 

43:48 the gra the program will does the
43:50 

43:50 following all right if the player score
43:53 

43:53 is less than 50 point okay so the input
43:55 

43:55 here what is that score okay s c o r e
43:59 

43:59 okay and the remaining life okay let's
44:02 

44:02 say I put l all right so if the score is
44:05 

44:05 less than 50 less than 50, let's say 49,
44:09 

44:09 then it always add 50 point on top of
44:12 

44:12 the uh current point. Okay? Otherwise,
44:16 

44:16 if the rem remaining lives are greater
44:19 

44:19 than three, it triples the score of the
44:22 

44:22 player. Okay? Otherwise, it has 30 point
44:24 

44:24 to the current point. Wow. Okay. What is
44:27 

44:27 that? So complex uh uh logic here. Okay.
44:31 

44:31 So, what is that? We have uh if the
44:36 

44:36 player score is less than 50 point it
44:39 

44:39 will add okay 50 point. So what what is
44:42 

44:42 that? We have the score and it will
44:46 

44:46 return
44:48 

44:48 uh if it is less than 50 then plus 50.
44:52 

44:52 Okay.
44:54 

44:54 Otherwise if remaining lives are greater
44:56 

44:56 than three it triples the score of the
44:59 

44:59 player. Okay. Otherwise it add 30 points
45:01 

45:01 to the current point. Okay. So basically
45:03 

45:03 it return what is the the point uh the
45:06 

45:06 final point. Okay. All right. So how
45:08 

45:08 many partition here? All right. So based
45:11 

45:11 on this one we going to draw uh the uh
45:15 

45:15 uh xyaxis. Right. Okay. Maybe. Okay. So
45:19 

45:19 let's say we have the y-axis that
45:20 

45:20 consider the life. Okay. And we have the
45:23 

45:23 uh x-axis that consider the score. All
45:26 

45:26 right. If uh what is that life? Uh let's
45:31 

45:31 take a look at the point. Okay. So start
45:33 

45:33 with the first requirement. Score is
45:35 

45:35 less than 50 point. Okay. That's a
45:38 

45:38 point. Okay. That's a score 50. Okay.
45:41 

45:41 That's a on point. Otherwise, okay,
45:44 

45:44 score 49. What is that? Okay. Score
45:47 

45:47 score 49. Then this way score 50 is this
45:50 

45:50 way. And then we're going to look at the
45:53 

45:53 numbers of the uh what is that?
45:55 

45:55 Remaining lives. Okay.
45:57 

45:57 Okay.
45:58 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 10 of 17

45:58 uh with the uh score less than 59 uh
46:02 

46:02 less than 50 uh point then it always
46:06 

46:06 plus 50 to the current point. Okay. So
46:08 

46:08 this one all right it always return plus
46:11 

46:11 50 make sense. Okay regardless of the
46:14 

46:14 numbers of the lives. Okay that's why it
46:17 

46:17 cover everything. However when the score
46:21 

46:21 okay that's a else. If the score is
46:23 

46:23 greater than or equal 50 then if the
46:27 

46:27 remaining lives is greater than three.
46:29 

46:29 Okay. Now this one. Okay. Does the
46:31 

46:31 remaining life greater than three? It
46:34 

46:34 triples the score. Okay. Times three.
46:37 

46:37 otherwise as at 30 point. Okay, that
46:42 

46:42 means if my score is 51 and I have a
46:46 

46:46 life or uh what is that equal to I get
46:51 

46:51 30 point in addition to the existing
46:54 

46:54 one. Okay, make sense everyone? So how
46:56 

46:56 many test scenarios do we have here?
46:58 

46:58 Three. Okay, I have two little point. I
47:01 

47:01 don't need to think about the remaining
47:03 

47:03 lives at all. I have uh you know some
47:06 

47:06 point over 50 but little life that's a
47:10 

47:10 scenario another partition that and
47:12 

47:12 that's another partition okay when you
47:14 

47:14 draw this kind of analysis it helps you
47:18 

47:18 to come up with or break down the
47:19 

47:19 scenarios I I mean come up with the test
47:21 

47:21 scenarios really well okay
47:24 

47:24 so with this one with this scenarios how
47:27 

47:27 you should test it how you should come
47:29 

47:29 up with the test cases okay so what I
47:32 

47:32 would do right because the input is what
47:36 

47:36 the score and the remaining lives. Okay,
47:39 

47:39 what I would do you already have three
47:42 

47:42 test scenarios here that means I would
47:44 

47:44 test 49. Okay, regardless of anything.
47:48 

47:48 Okay, another one 50. Okay, and the
47:52 

47:52 decision about the lives here is number
47:54 

47:54 three. Okay, number three. It will
47:56 

47:56 return what? Triples time three. Times
47:60 

47:60 three. Okay, another test case 50 and
48:05 

48:05 remaining lives. Okay, sorry. I I did
48:07 

48:07 something wrong here.
48:11 

48:11 Okay.
48:12 

48:12 So for the second partition here, if the
48:15 

48:15 score is greater than or equal 50 but
48:17 

48:17 the remaining life is less than three,
48:19 

48:19 let's say I put two, I got three uh
48:22 

48:22 triples of the score. But if I put the
48:25 

48:25 three here, okay, then what is that?
48:27 

48:27 Plus 30. Okay, make sense? And this one
48:30 

48:30 just return
48:32 

48:32 okay plus 50 point based on this
48:36 

48:36 requirement. Okay, make sense? Yeah.
48:44 

48:44 Okay. Ah, I cover everything. Okay.
48:46 

48:46 Based on that one, you come up with the
48:48 

48:48 boundary values and then you can extend.
48:51 

48:51 Okay. Extend with the boundary extend
48:54 

48:54 the initial test cases with the using
48:57 

48:57 the boundary value analysis as well.
48:59 

48:59 Okay. Yeah.
49:02 

49:02 All right.
49:04 

49:04 Okay. Next example. credit card applic
49:08 

49:08 uh credit card limit same this one we're
49:11 

49:11 going to apply both equivalence
49:12 

49:12 partitioning and the bing value analysis
49:16 

49:16 all right okay based on this requirement
49:21 

49:21 we going to what is that uh we want to
49:25 

49:25 check the credit card uh minimum credit
49:28 

49:28 card limit okay uh so
49:32 

49:32 okay this is a credit card application
49:35 

49:35 that means uh uh we need normally when
49:38 

49:38 you uh apply for a credit card you need
49:40 

49:40 to input the minimum credit card limit
49:43 

49:43 and it will return true if uh it is over
49:47 

49:47 100 otherwise false okay so that's the
49:49 

49:49 minimum 500 that means the battery value
49:52 

49:52 is 500 let's draw this line okay and you
49:55 

49:55 have 500 here okay what I would test is
49:59 

49:59 499
50:01 

50:01 and another one is a 51 and because the
50:05 

50:05 credit limit cannot be less than zero.
50:08 

50:08 So I would have another uh partition
50:12 

50:12 here. Okay. So how many partition do we
50:14 

50:14 have? Uh one. Okay. Two.
50:19 

50:19 Sorry. Yeah. Yeah. One. One.
50:24 

50:24 Yeah. One. Okay. Two. Yeah. Is that
50:28 

50:28 correct? No, not really. One second.
50:32 

50:32 Yeah. Anyway, we don't need to write
50:34 

50:34 down the the classes. Okay, but let's do
50:37 

50:37 the mapping. All right, let's say the
50:39 

50:39 class one is between uh zero equal to
50:45 

50:45 uh sorry if the amount is between 0 to
50:48 

50:48 500. Okay, that means uh what you really
50:51 

50:51 want to test. What is that? I I get
50:54 

50:54 confused myself. Okay, let me try again.
50:57 

50:57 Okay, let me repeat again. So you have
50:59 

50:59 the the the range here the the domain
51:03 

51:03 input which is the uh credit limit
51:06 

51:06 amount. All right. And then you
51:08 

51:08 partition. Okay. Let's forget about
51:10 

51:10 forget about this one. So basically you
51:12 

51:12 will have uh a few classes here. I would
51:14 

51:14 say five. All right. Five four five


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 11 of 17

51:18 

51:18 here. Okay. What you really want to
51:20 

51:20 test? Okay. Anything below zero it
51:23 

51:23 should return false. Anything between 0
51:26 

51:26 to 499 it will return true. Okay.
51:29 

51:29 Between
51:31 

51:31 uh not not between but I mean if it is
51:34 

51:34 uh 500
51:37 

51:37 no minimum credit limit. Okay. It should
51:40 

51:40 not return true. It should return false.
51:42 

51:42 Okay. And the 500 that's the on point
51:45 

51:45 value. If we return true and the 501
51:49 

51:49 will be true as well. So anything over
51:51 

51:51 than this will be true. Okay.
51:54 

51:54 So it's not really the partition in the
51:56 

51:56 four and the five. So and then once you
51:59 

51:59 have the equivalence partition here and
52:01 

52:01 then you come up with the test cases
52:03 

52:03 right around zero you might want to test
52:06 

52:06 the minus one. Okay that's this one uh
52:09 

52:09 zero you want to test the zero you want
52:11 

52:11 to test the one as well or two as well.
52:14 

52:14 So all of these it should return false.
52:17 

52:17 Okay. Yeah. And then you have another
52:21 

52:21 value around uh 500. Okay. you have 500
52:24 

52:24 as a uh value in the middle. All right?
52:27 

52:27 So 500 will be true but 1499 it will be
52:31 

52:31 false. 501 it will be true. And
52:35 

52:35 sometimes you can test the decimal
52:36 

52:36 numbers as well. You can test the uh non
52:40 

52:40 uh numbers as well. Okay. So that could
52:42 

52:42 be uh another classes that you may want
52:45 

52:45 to think about. So the class are like
52:47 

52:47 test scenarios just the way to help you
52:50 

52:50 you know to come up with the test
52:52 

52:52 scenarios. Okay. So question is on point
52:55 

52:55 value testing a part of the battery
52:57 

52:57 value where you uh battery uh testing.
53:01 

53:01 Yes. Yes. I mean the the equivalence
53:06 

53:06 partitioning testing the BVA battery
53:08 

53:08 value is just a technique to think about
53:12 

53:12 uh how should we create the test cases.
53:15 

53:15 Okay. And then both techniques may
53:18 

53:18 generate the same test cases that that's
53:20 

53:20 totally fine. Okay. But uh the point is
53:24 

53:24 not about what is that the point is not
53:27 

53:27 about which technique will uh test the
53:30 

53:30 500.
53:31 

53:31 Okay. It's not it's not about that
53:33 

53:33 point. Okay. So yeah. Okay. All right.
53:36 

53:36 Sorry. Back to your question. Is on
53:39 

53:39 point testing a part of the battery
53:40 

53:40 value testing? Yes. Okay. So we want to
53:43 

53:43 test the the on point uh value as well.
53:46 

53:46 Okay, that might be better
53:50 

53:50 otherwise I I will be overthinking.
53:52 

53:52 Okay. All right. So many of you have
53:55 

53:55 seen the the gym eligibility uh from uh
53:59 

53:59 last week and then someone uh uh asked
54:02 

54:02 me that yeah why don't we apply the equ
54:05 

54:05 uh the equivalence partitioning or the
54:07 

54:07 boundary value analysis together right?
54:10 

54:10 So let's say if we do that and then uh
54:13 

54:13 we instead of randomly uh select the
54:16 

54:16 representative values and then we just
54:18 

54:18 test only the boundary value instead
54:21 

54:21 right and because you have the input
54:24 

54:24 domain as the uh uh percentage which is
54:27 

54:27 an integer once you break down into the
54:29 

54:29 partition and then you come up with uh
54:32 

54:32 the test cases around the binary value
54:35 

54:35 here. Okay, this is really simple. I
54:38 

54:38 don't want to repeat again.
54:40 

54:40 Okay. Unless you have any question, feel
54:42 

54:42 free to ask me. All right. Decision
54:45 

54:45 table. Okay. So, sometimes uh the input
54:49 

54:49 number to the function may be uh how can
54:52 

54:52 I say uh there are different types of
54:54 

54:54 the input. It could be range, it could
54:57 

54:57 be uh what is that the true false
55:01 

55:01 boolean. Okay. It could be string
55:03 

55:03 character. So that we need to apply
55:06 

55:06 different uh testing technique to it.
55:08 

55:08 Okay. And sometimes there are some there
55:11 

55:11 are conditions, right? Let's say the
55:13 

55:13 username the input is a string. The
55:15 

55:15 password is also a string. But when we
55:18 

55:18 check it's not about whether username
55:20 

55:20 contain some certain types of the
55:23 

55:23 character or not. But it's about whether
55:25 

55:25 the username match the database or not
55:27 

55:27 and the password match the database or
55:30 

55:30 not. So right now it becomes a
55:32 

55:32 condition. We want to test the
55:34 

55:34 conditions of both inputs, right?
55:36 

55:36 Whether the username is correct,
55:38 

55:38 password is correct and then we can
55:41 

55:41 display the home screen. Otherwise, uh
55:43 

55:43 when any of them is wrong or both of
55:45 

55:45 them is wrong, then we should uh display
55:48 

55:48 an error message. Okay, the decision
55:50 

55:50 table could help you to come up with
55:52 

55:52 what are the possible uh scenarios based
55:55 

55:55 on the condition that you have. You just
55:57 

55:57 build the truth table here. True, true,
55:59 

55:59 true, false, false, true, false, four,
56:00 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 12 of 17

56:00 and then all done. Okay, that's a
56:02 

56:02 decision table.
56:04 

56:04 Okay, let's say you want to calculate uh
56:07 

56:07 this is another example. Uh let's say
56:09 

56:09 you want to calculate a standard
56:11 

56:11 deductions of the tax. Okay, taxable
56:13 

56:13 income. Sometime different uh countries,
56:16 

56:16 different government, you know, apply
56:19 

56:19 different uh uh conditions, right? To uh
56:23 

56:23 to apply the tax. Okay, this is an
56:25 

56:25 example. Let's go through something
56:26 

56:26 together. If you are single, if you are
56:30 

56:30 single, that means you have no uh no
56:32 

56:32 spouse at all. If you are uh whether you
56:36 

56:36 are age over 65 or not, okay? No, that
56:39 

56:39 means you are young. Okay? Uh whether
56:42 

56:42 you're blind uh your spouse has uh some
56:45 

56:45 disability or not. Is uh is someone bl
56:48 

56:48 is your spouse blind? If no, you're
56:51 

56:51 going to get uh this deduction amount
56:53 

56:53 4750.
56:56 

56:56 uh if yes then you're going going to get
56:58 

56:58 a higher amount that kind of thing. This
56:60 

56:60 is more like a logic or business rules.
57:03 

57:03 Okay, because of the the condition here
57:07 

57:07 is really complex, right? So that's why
57:10 

57:10 you really want to build uh a decision
57:12 

57:12 table to help you come up with the test
57:15 

57:15 cases. Then you know the scenarios. Oh
57:17 

57:17 yeah. When the someone is single uh and
57:21 

57:21 young, you know, with uh and uh his or
57:24 

57:24 her spouse is not blind, then they're
57:26 

57:26 going to get this kind of amount. A B
57:28 

57:28 CD. Okay. Decision table really helps
57:30 

57:30 you here. Yeah.
57:35 

57:35 Okay. Next step. Uh next example, loan
57:39 

57:39 approval decision table. Okay. Uh let's
57:42 

57:42 say you uh want to test a loan approval
57:45 

57:45 system and the the loan approval uh the
57:49 

57:49 loan application uh approval decision
57:52 

57:52 really depends on the credit score and
57:54 

57:54 the income level. Okay. And here is a an
57:58 

57:58 examples of the decision table. Right?
57:60 

58:00 If the credit score is high, income
58:02 

58:02 level is high, then uh the expected
58:05 

58:05 output could be approved. Uh if the
58:08 

58:08 credit score is high, income is low,
58:10 

58:10 then it could be a reject one. Okay. And
58:12 

58:12 so far and so forth. Okay. Yeah.
58:16 

58:16 All right. Next example. Let's say you
58:18 

58:18 want to test online shopping cart
58:20 

58:20 discount. Okay. Sometimes you have
58:22 

58:22 different types of the membership. Uh if
58:25 

58:25 uh you are a regular membership but
58:27 

58:27 purchase amount greater or equal than
58:29 

58:29 100, you're going you're going to get
58:32 

58:32 5%.
58:33 

58:33 uh if uh you know uh you are a regular
58:36 

58:36 member but the purchase amount is less
58:39 

58:39 than 100 you will then you will not get
58:41 

58:41 any discount at all. However, if you are
58:44 

58:44 premium okay purchase amount is greater
58:46 

58:46 than or equal 100 you get 10 otherwise
58:50 

58:50 five. Okay. So based on this kind of the
58:53 

58:53 the requirement you can translate into a
58:56 

58:56 decision table to help you what are the
58:58 

58:58 possible scenarios that you really want
58:60 

58:60 to test and then you just uh derive the
59:02 

59:02 test cases. Make sense?
59:07 

59:07 Yep. Okay. The last technique which is
59:11 

59:11 uh really difficult. Okay. Category
59:13 

59:13 partition testing. Okay.
59:22 

59:22 So category partition testing was uh
59:25 

59:25 invented uh in 1988. Okay. And it is a
59:30 

59:30 technique to efficiently test the
59:32 

59:32 combinations of the input in a system by
59:35 

59:35 categorizing them into different
59:37 

59:37 equivalent classes and then select a
59:40 

59:40 representative values. Okay. All right.
59:43 

59:43 I I really want to say that this is just
59:45 

59:45 a technique. The way you test uh whether
59:48 

59:48 it is comprehensive or not it really
59:51 

59:51 depends on you. Okay. Well in real world
59:53 

59:53 scenarios you want to test as much as
59:55 

59:55 possible so that it will it will not
59:57 

59:57 trigger any errors. All right.
60:01 

60:01 Okay. So what is the difference between
60:03 

60:03 equivalence partition testing and
60:05 

60:05 category partition testing. Okay. So
60:08 

60:08 equivalence divide the input domain okay
60:11 

60:11 into the class but the category
60:13 

60:13 partition only focus on the combinations
60:16 

60:16 of the input. All right. So let's say
60:18 

60:18 okay go back to this one. Let's say uh
60:23 

60:23 yeah yeah yeah. So let's say what is
60:25 

60:25 that
60:27 

60:27 when you think about the equivalence
60:29 

60:29 partition testing I give you examples
60:31 

60:31 about uh the leap year. Okay. So the
60:34 

60:34 input is the the range still the input
60:36 

60:36 range and then with a given range you
60:39 

60:39 divide into the partition. Okay. However
60:42 

60:42 for the category you have input can be
60:45 

60:45 something. Okay. It could be a string.
60:47 

60:47 It could be number. But the number
60:49 

60:49 itself has its own meaning. Okay.
60:54 

60:54 Whether a username some certain username


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 13 of 17

60:57 

60:57 match the database and then it becomes
60:59 

60:59 true. Right? Because the username is
61:01 

61:01 valid and the password is valid or the
61:04 

61:04 credit score is above a threshold then
61:06 

61:06 it is uh considered as true you know.
61:10 

61:10 Yeah. That kind of thing. All right.
61:12 

61:12 Okay. The step here you first identify
61:15 

61:15 the testable input variables, understand
61:17 

61:17 the characteristic, identify the
61:19 

61:19 constraint, generate the test frame, and
61:21 

61:21 then generate the test cases. Easy like
61:24 

61:24 that. Okay. Let's take a look at the
61:26 

61:26 example together so that you understand
61:29 

61:29 better. Okay. Let's say this is just a
61:32 

61:32 user registration form or user login
61:34 

61:34 form. Yeah. Yeah. User registration
61:36 

61:36 form. And then you want to uh detect you
61:39 

61:39 know whether the username is at which
61:42 

61:42 size the short one, medium one or the
61:44 

61:44 long one or whether the password is
61:47 

61:47 weak, medium or strong. All right. And
61:50 

61:50 then you define some certain criterias
61:52 

61:52 about uh the the the the streng
61:57 

61:57 right that weak it means that they are
61:59 

61:59 all lower case but if you mix something
62:01 

62:01 is considered as media. However, when
62:04 

62:04 you include the special characters, then
62:06 

62:06 you consider it as a strong and then the
62:09 

62:09 user registration form should pass.
62:12 

62:12 Okay, should go ahead proceed to the
62:14 

62:14 next step if okay if it is a long
62:17 

62:17 username and the password is strong.
62:20 

62:20 Okay, only this condition we can move to
62:22 

62:22 the next step otherwise no. Okay,
62:26 

62:26 let's do it together. First you identify
62:29 

62:29 the independently testable input
62:32 

62:32 variables and in this case it is
62:34 

62:34 username and the password. Make sense?
62:38 

62:38 And then you want to understand the
62:39 

62:39 character characteristics of each
62:41 

62:41 variable. Okay. So you know that with
62:44 

62:44 the username you have three potential
62:47 

62:47 values here. Short, medium and the long.
62:50 

62:50 With the password there are pot three
62:52 

62:52 potential values here. Weak, medium and
62:55 

62:55 the strong. Okay. And then you identify
62:58 

62:58 the constraint among the choices either
63:01 

63:01 invalid username and the invalid
63:03 

63:03 password is considered invalid at uh all
63:06 

63:06 the time. Okay. So it will never be
63:09 

63:09 valid. Okay. And then because what is
63:12 

63:12 that you have three uh scenarios here
63:15 

63:15 you have three scenarios here. You
63:17 

63:17 generate the test uh scenarios right?
63:20 

63:20 Three okay times three. Then how many
63:24 

63:24 you have in in total here? you have nine
63:27 

63:27 valid test frame or the test scenarios.
63:29 

63:29 All right. And then you can come up with
63:31 

63:31 another one valid uh sorry one invalid
63:34 

63:34 test frame as well. So in total it
63:37 

63:37 becomes 10 test frame. Okay. Then once
63:40 

63:40 you know all of the combination right
63:43 

63:43 three * 3 + 1 you have 10 scenarios.
63:47 

63:47 Then you build the decision table. Okay.
63:50 

63:50 whether the username is short, weak,
63:52 

63:52 short, medium, short, strong, all of the
63:54 

63:54 possible combination. Okay? And then you
63:58 

63:58 know the combination and then you derive
63:60 

64:00 the test input. Okay? Come up with the
64:02 

64:02 test input. For example, the username is
64:05 

64:05 short ABC and the password is weak
64:07 

64:07 because lowerase. Okay, ABC. The
64:10 

64:10 expected output it means that false, not
64:13 

64:13 allow at all. And there is only one uh
64:16 

64:16 scenarios here that is allowed. Okay. So
64:19 

64:19 in total basically this is help you okay
64:21 

64:21 this is a technique to help you first
64:24 

64:24 okay come up with the test scenarios
64:27 

64:27 come up with the test uh test cases the
64:30 

64:30 test input and then what would be the
64:32 

64:32 expected output write the assertion
64:34 

64:34 function and then test your own code
64:36 

64:36 make sense
64:39 

64:39 okay
64:42 

64:42 so you're going to apply all of this
64:44 

64:44 technique in the uh assessment for okay
64:47 

64:47 Just FYI. Yeah. Christmas Christmas
64:51 

64:51 discount. Okay. We want to This is the
64:53 

64:53 spec. We offer a discount during
64:56 

64:56 Christmas. If it is a Christmas, we give
64:58 

64:58 15% discount if the total amount of the
65:01 

65:01 order is at least 500. If it's not
65:05 

65:05 Christmas, then no discount at all. All
65:07 

65:07 right. So, what is the first? Let's do
65:11 

65:11 it together. Identify the independently
65:14 

65:14 testable input variables here. So the
65:17 

65:17 first one is the date is it Christmas or
65:20 

65:20 if it's not Christmas right the amount
65:23 

65:23 okay whether the amount is greater than
65:26 

65:26 500 or not that kind of thing all right
65:28 

65:28 so once you know the understand the
65:30 

65:30 characteristic of each of the variables
65:33 

65:33 then you yeah as I just mentioned like
65:35 

65:35 few seconds ago okay the date whether it
65:38 

65:38 is Christmas or not Christmas and the
65:40 

65:40 amount is actually 500 or or less than
65:45 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 14 of 17

65:45 500 or not 500 00 that kind of thing.
65:47 

65:47 Actually, it should be just not but it
65:49 

65:49 should be uh less than. Okay.
65:53 

65:53 Identify the constraint. All right.
65:55 

65:55 Identify the constraint among the
65:57 

65:57 choices. No constraint for this case.
65:60 

65:60 Okay. Which is good. Let's generate a
66:02 

66:02 test frame because the date has two
66:04 

66:04 option amount has two option two po two
66:07 

66:07 potential scenarios. So in total we can
66:10 

66:10 generate four uh valid uh test scenarios
66:13 

66:13 and another one invalid test scenarios.
66:16 

66:16 All right. So in total you got five.
66:18 

66:18 Yeah. And then once you break it down
66:21 

66:21 into five scenarios you come up with the
66:23 

66:23 test cases. All right. And the Christmas
66:26 

66:26 okay 500 on the Christmas day the input
66:29 

66:29 amount is 500 and then you get 15%
66:32 

66:32 discount. Okay. And because at least
66:35 

66:35 that means it could be 51 as well.
66:38 

66:38 Actually I should not say not but it
66:39 

66:39 should be less than 500 and the test
66:42 

66:42 input could be 499. Right. Okay, make
66:45 

66:45 sense? And this is also $4.99. Yeah,
66:49 

66:49 makes sense everyone. Yeah.
66:55 

66:55 Okay. Any questions so far?
66:59 

66:59 Otherwise,
67:02 

67:02 next one. Next one. Okay. Chocolate
67:04 

67:04 bars. This is a very fun uh uh very fun
67:09 

67:09 uh example. I always like this one.
67:12 

67:12 Okay. So this is a box of the chocolate.
67:16 

67:16 All right. And the rules here, okay, we
67:18 

67:18 are in the chocolate factory. The rules
67:21 

67:21 here is that we want to make a package
67:23 

67:23 of the total kilos of chocolate. Okay.
67:25 

67:25 So this box is 1 kilo. 1 kg chocolate
67:29 

67:29 bars. Okay. We have a small bars 1 kilo
67:33 

67:33 each. Okay. 1 kilo each. No. Okay. One
67:37 

67:37 second. One second. Yeah.
67:41 

67:41 Yeah. So we have a small bar small only
67:44 

67:44 one. Okay. And the big bar here five
67:49 

67:49 which is equal 5 kilos and the
67:53 

67:53 the logic. Okay. Here the the rules here
67:56 

67:56 is that we always use big bars before
67:59 

67:59 the small bars. All right. Okay. Wow.
68:05 

68:05 That's a very difficult one. Okay. I'm
68:07 

68:07 going to give you uh a minute or so.
68:10 

68:10 Okay. to think about how should we uh do
68:14 

68:14 this kind of thing. All right.
68:20 

68:20 All right. So if you remember we first
68:24 

68:24 we need to identify the uh uh
68:27 

68:27 independently testable input variables.
68:29 

68:29 Okay. And in this case what do we need?
68:32 

68:32 Okay. We need the numbers of the small
68:35 

68:35 bars that we have, the numbers of the
68:37 

68:37 big bars that we have, and then how many
68:40 

68:40 total kilos that we want to make in this
68:42 

68:42 box. All right, the box of uh the the
68:46 

68:46 chocolate is also variable as well.
68:48 

68:48 Okay, and the output it should return
68:51 

68:51 how many small bars that we need to use.
68:54 

68:54 Okay, or return minus one if it cannot
68:56 

68:56 be done at all. All right, let's take a
68:59 

68:59 look at this example. We have seven
69:02 

69:02 small bars in the stock. We have three
69:04 

69:04 big bars in the stock. We want to make
69:08 

69:08 20. Okay.
69:11 

69:11 The rule is that we need to use the big
69:13 

69:13 bars before the small bars. Okay. We
69:16 

69:16 need to use the big bars before the
69:18 

69:18 small bar. Okay. Because we have three
69:21 

69:21 big bars. So, how many we need to use
69:23 

69:23 the big bar first, right? So, how many
69:27 

69:27 chocolate do we have now? 15. Okay,
69:30 

69:30 because 3 * 5 here, right? 3 * 5 = 15.
69:35 

69:35 Plus, how many
69:38 

69:38 how many small bars that we need to use
69:40 

69:40 to make 20? Five. Another five. Is it
69:44 

69:44 possible? Yes. Still less than seven.
69:47 

69:47 Okay. So, the return Okay. The return of
69:51 

69:51 this function, it should return five.
69:54 

69:54 Does it make sense? Return the numbers
69:56 

69:56 of the small bars to use. Okay. If you
69:59 

69:59 get this one, can you say thumbs up in
70:02 

70:02 the Zoom chat? Okay. Or say something.
70:05 

70:05 Yes. Oh, good. I got it. Yeah.
70:12 

70:12 Okay. Very good. Thank you. All right.
70:16 

70:16 Okay. This is clear. All right. Let's
70:19 

70:19 move on. This is like I tried to do
70:21 

70:21 some, you know, random testing here,
70:24 

70:24 exploratory testing, right? It's not
70:26 

70:26 really systematic at all. But the
70:28 

70:28 question is that how should we test it
70:30 

70:30 systematically? Okay. Okay. Let's do it
70:33 

70:33 together. All right. So first we know
70:36 

70:36 that uh the input variables is the
70:39 

70:39 small, the big and the total. We all
70:42 

70:42 agree. All right. Thick. Now we want to
70:46 

70:46 understand the characteristic of the
70:48 

70:48 domain uh input variable here. Right?
70:52 

70:52 There are uh the valid input. What does
70:55 


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 15 of 17

70:55 it mean? So, we use all all of the small
70:58 

70:58 bars to make the package. We use all of
71:01 

71:01 the big bars to make the package. For
71:03 

71:03 example, right? Uh let's say we want to
71:06 

71:06 make five uh total kilos, you know, go
71:10 

71:10 back a little bit. Okay. Let's say we
71:13 

71:13 have five small bars. We don't have big
71:16 

71:16 bars at all. And then it should return
71:19 

71:19 how many? Five. And then we want five.
71:22 

71:22 Okay. We have five small. We don't have
71:26 

71:26 uh big bar. We want five and it should
71:28 

71:28 return five. Do you agree with me? Yes
71:32 

71:32 or no? Yes. Okay.
71:35 

71:35 Another scenarios we use the big
71:37 

71:37 chocolate bars only. Okay. That means we
71:40 

71:40 don't have zero uh sorry we don't have
71:42 

71:42 small bars. We have only one bar, one
71:46 

71:46 big bar. Okay. And because we want to
71:49 

71:49 make five kilo. So how many small bars
71:52 

71:52 do we need to use? zero right because we
71:55 

71:55 use a big bar that add uh only all right
71:59 

71:59 and this is similar to the previous
72:01 

72:01 example that I give to you we use both
72:04 

72:04 the small and the big bar okay let's do
72:06 

72:06 it together let's say we have two small
72:10 

72:10 bar we have one big bar and then we want
72:14 

72:14 to make what is that 7 kilograms of the
72:18 

72:18 uh chocolate how many uh small bars we
72:22 

72:22 need to use it will be two. Make sense?
72:25 

72:25 Okay. We want to make seven. We use one
72:27 

72:27 big bar and then we use the remaining
72:29 

72:29 small bar two.
72:31 

72:31 However, there are some other invalid
72:34 

72:34 input as well. Like not possible. We
72:37 

72:37 cannot break it, right? For example, we
72:39 

72:39 don't have enough bars. Okay, that means
72:42 

72:42 what? What is that? The total is greater
72:44 

72:44 than the small and the big bars. That
72:46 

72:46 kind of thing. Okay. Or not from the
72:48 

72:48 spec at all. That's a invalid input,
72:50 

72:50 right? Okay. So we know that okay what
72:54 

72:54 we can do generate the test frame okay
72:56 

72:56 we have three scenarios okay here okay
72:60 

72:60 that's a three valid and the two invalid
73:03 

73:03 so in total we got five okay we got five
73:07 

73:07 once you have the five test frame then
73:09 

73:09 you can create the test cases okay this
73:13 

73:13 is uh similar to what I did all right
73:16 

73:16 the same I don't want to repeat it okay
73:20 

73:20 however is it systemat Noticing enough,
73:22 

73:22 right? Looks like we already got five
73:25 

73:25 test frame test scenarios. Sounds like
73:27 

73:27 we are doing great. Okay, but we haven't
73:30 

73:30 applied the binary value analysis here,
73:33 

73:33 right? We haven't test the value. What
73:36 

73:36 if? What if everyone? What if? Okay.
73:40 

73:40 Okay. Not what if, but the the question.
73:43 

73:43 Okay, I'm I'm going too far. Okay. Let's
73:45 

73:45 go back a little bit. Okay. Let's say
73:47 

73:47 for this partition. Okay. This partition
73:50 

73:50 we want to test the big bar only only
73:52 

73:52 big bar we have five small three big we
73:55 

73:55 want to make 10. All right. Uh
73:59 

73:59 total 10. Uh what we can do? We use two
74:02 

74:02 big uh too big. We don't need to use uh
74:05 

74:05 small. So it should return zero. All
74:07 

74:07 right.
74:08 

74:08 If you look at this example, right? Uh
74:12 

74:12 we have small. Okay. Let's say if you
74:14 

74:14 keep it fixed number we have five all
74:17 

74:17 the time. Uh but if you change the three
74:20 

74:20 here change the big bars. Okay. And
74:24 

74:24 change the what is that? Uh uh 10. Okay.
74:29 

74:29 And the return value, right? The return
74:31 

74:31 value. Let's say this is requirement.
74:34 

74:34 Okay. Uh you want to make uh 10. So the
74:38 

74:38 return here will be zero. Make sense?
74:41 

74:41 Because you use two big bar. You don't
74:43 

74:43 use the small and same to this one also
74:48 

74:48 zero. This is also zero. This is also
74:50 

74:50 zero. Why we do that? All right. Like it
74:53 

74:53 doesn't make any sense. Okay. It just
74:55 

74:55 returns zero. What does it mean? It is
74:57 

74:57 like really redundant. Okay. That's why
75:00 

75:00 the question is that which test input
75:03 

75:03 should I use like all of them?
75:07 

75:07 Okay. Or just one of them. But which one
75:10 

75:10 is more effective? Right?
75:12 

75:12 Is there anything missing? All right.
75:15 

75:15 What about the boundary? Why don't we
75:17 

75:17 test the boundary? Okay. So, the
75:20 

75:20 boundary of the big bar here is that we
75:22 

75:22 whether we have big bar or not big bar,
75:24 

75:24 right? Why we start from three? It
75:26 

75:26 doesn't make any sense. Okay. Scratch
75:29 

75:29 it. Okay. Scratch it. Get it away. Only
75:32 

75:32 big bars. It means that we have one bar
75:35 

75:35 or we never have the the big bar. Okay.
75:38 

75:38 What about we test this one? That looks
75:41 

75:41 better, right? Big zero. Okay. And then


## Week 9 | Transcripts

**Source:** `Week9\Week 9 - Blackbox Testing.txt`

**Unit:** Transcript chunk 16 of 17

75:44 

75:44 we want 10. What it should return? Minus
75:47 

75:47 one. We cannot make it. Okay. We cannot
75:50 

75:50 make the the the chocolate bar. Okay.
75:54 

75:54 What about another battery uh value,
75:57 

75:57 right? So we have the small equal five.
75:60 

75:60 The big equal one. The total what is
76:03 

76:03 that? The total. The total here let's
76:06 

76:06 say 10. Okay. Uh the first one here
76:11 

76:11 return minus one and this one it returns
76:14 

76:14 zero. All right. What about another one
76:17 

76:17 if I want to return one right? If I want
76:20 

76:20 to return one then the small keep it
76:22 

76:22 fixed five. Okay. And the big bar we
76:25 

76:25 have
76:27 

76:27 uh what is that two?
76:30 

76:30 No that doesn't make any sense at all.
76:33 

76:33 Okay. Anyway. All right. Okay. The
76:37 

76:37 battery. Okay. So in short chart we need
76:38 

76:38 to test the bar but how can we derive?
76:41 

76:41 Okay, that's better example. Let's say
76:44 

76:44 if you want to test the small bar only.
76:46 

76:46 All right. And as I told you that the
76:48 

76:48 small bar the input range here is that
76:52 

76:52 whether we have uh one bar or not not uh
76:57 

76:57 no no chocolates no small bar at all or
77:00 

77:00 minus one. Okay. Let's say
77:04 

77:04 we keep uh everything fixed here. Okay.
77:07 

77:07 And only vary this one, right?
77:10 

77:10 uh minus one. Okay. Uh small minus one.
77:15 

77:15 That means we don't have uh that's a
77:16 

77:16 invalid input. It should return minus
77:18 

77:18 one. Make sense? Okay. Next one. We want
77:22 

77:22 uh to use only uh like don't use the
77:24 

77:24 small bar at all. Don't use the small
77:26 

77:26 bar at all. So that means we have
77:28 

77:28 nothing. Seriously. Okay. And then we
77:31 

77:31 want to use only one small bar. Okay.
77:34 

77:34 One small bar. It means that we don't
77:35 

77:35 have big bars. We want one. And then we
77:38 

77:38 have only one small bar. That's why we
77:40 

77:40 use okay one small bar and now so far
77:43 

77:43 and so forth that's two okay so
77:46 

77:46 apologies one second
77:51 

77:51 so if you want to apply the boundary
77:53 

77:53 value analysis this is an example to
77:55 

77:55 apply into this one okay this is only
77:59 

77:59 small bar what if the big bars okay so
78:02 

78:02 what you do you fix uh keep the small
78:06 

78:06 bar okay zero all All right. And then
78:11 

78:11 you want to test the boundary here. All
78:13 

78:13 right. Whether it returns minus one,
78:15 

78:15 zero, zero, that kind of thing
78:17 

78:17 whatsoever. Okay. You want to test here
78:19 

78:19 0 1 2 3. That's the input range of the
78:22 

78:22 big bus. Okay. Okay. With the zero
78:26 

78:26 small. Okay. Uh zero big. What? And we
78:30 

78:30 want total five. Output is minus one.
78:32 

78:32 Okay. We cannot make it.
78:35 

78:35 Zero small, one big. We want five. Yes,
78:38 

78:38 we can make it. But we don't need any uh
78:40 

78:40 small bar at all. We have zero small
78:43 

78:43 bar. We have too big. We want 10. We
78:46 

78:46 don't need zero uh we we don't need to
78:48 

78:48 make the zero small bars at all. Okay.
78:50 

78:50 That kind of thing. All right. This is
78:51 

78:51 an example. Yeah. So once you apply the
78:55 

78:55 boundary value analysis you can have
78:58 

78:58 more test cases and then rather than
79:00 

79:00 only five test cases here then it will
79:03 

79:03 be a bunch and you might be able to
79:05 

79:05 detect more bugs because uh because you
79:08 

79:08 apply the what is that the uh what is
79:12 

79:12 that the b uh equivalence okay
79:15 

79:15 partitioning uh technique all right okay
79:17 

79:17 that's all
79:19 

79:19 last technique uh probably last okay I
79:24 

79:24 Combinatorial testing is a technique to
79:26 

79:26 systematically generate the test cases
79:29 

79:29 by considering all of the various combin
79:32 

79:32 combinations of the input parameters. So
79:35 

79:35 basically it's just uh yeah cartesian of
79:38 

79:38 the product of the set right. So just uh
79:41 

79:41 combine everything together. Let's say
79:43 

79:43 give an example here. Let's take a look.
79:48 

79:48 Let's say you want to test a web
79:49 

79:49 application on different combinations of
79:51 

79:51 the browser. You consider Chrome,
79:54 

79:54 Firefox and the Safari. You have three
79:56 

79:56 operating system. How many test
79:58 

79:58 scenarios you can come up with? Three *
80:00 

80:00 three equal nine. Done. Easy. Okay. Uh
80:04 

80:04 three scenarios for the mobile app. Uh
80:07 

80:07 three mobile phones. In total, you got
80:09 

80:09 nine. Again, easy. All right. Let's take
80:11 

80:11 a look at this one. Network protocol
80:13 

80:13 implementation. You got three. Okay.
80:16 

80:16 message type, request respond error and
80:19 

80:19 the network conditions at the low
80:21 

80:21 bandwidth, high latency and the packet
80:23 

80:23 loss. So in total, what do we need? 3 *
80:26 

80:26 3 = 9. All way too easy. Okay. Test the
80:30 

80:30 router from f firmware by configuring
80:32 

80:32 various combinations of the security
80:34
