# FIT5136 Transcripts Extract - Part 06 of 10

- Category: `transcripts`
- Week range: Week 6 to Week 7
- Token count (`o200k_base`): 27098
- Scope: Week1-Week11 local course files; `Assignment` excluded
- Output file: `FIT5136_transcripts_part_06_W06-W07.md`
- Extraction note: body text is copied/extracted from the listed local files; Markdown headings were added only for source, page, and chunk navigation.

## Sources Covered In This Part

- `Week6\W6 Lecture Transcript.md`
- `Week7\Week 7 - Software Quality and Testing.txt`

---

## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 3 of 8

21:52
Software architecture. Uh, architect. They document the decisions and the rationale so the rest of the team can follow up.
22:03
They assess technical waste and non-functional requirements like security, scalability or performance.
22:13
They recover legacy system when things go wrong, refactoring or rebuild broken architectures,
22:21
and they maintain the architecture vision throughout the lifecycle.
22:29
Ensure the system invokes responsibility responsibly.
22:33
Um, they are not just ascended about to backpack a bridge.
22:38
That business makes the technical decisions and a few should provide the system.
22:42
Um, here's the link of the few tree deaths. Help me to understand, uh, this system architect.
22:48
Software architect, uh, talks about, uh, what makes a good architect.
22:55
On your assessment to the highlight two parts, you have the opportunity to experience what a software architect like,
23:04
especially for the designing and up documentation.
23:11
Right now we know what a software architecture or what a software architecture.
23:17
What does the software architecture? Now let's explore some of the UX, um, software architecture patterns.
23:23
Architectural part and help us to share proven solutions to recurring designing problem.
23:35
Think of them as reusable templates. Each order captures what kind of structure it defines.
23:42
One it is useful and one is not useful.
23:50
Those aren't how level parties like Stack or Singleton.
23:54
They operate at the system level. We usually describe them racially, with diagrams and table, summarising pros, cons and um, and their abilities.
23:58
So rather than, um, think about the wells, we apply the specific products that are already known to work in a specific context,
24:12
whether it's building modular apps or client server system or microservices.
24:23
Here are a snapshot of some common areas of.
24:31
Uh, of some common, uh, architecture parties you probably can come to in real world of the system.
24:35
Uh, I've talked about some of the parties that you might encounter in your study across different units.
24:43
The first one, the mode of is called, um, sort of PC mode or stand for boundary control and and similar.
24:52
This model usually used in early object modelling.
25:00
It will help us to define the UI logic and data representation in a clear way.
25:04
MVC model stands for, uh, Modal View Controller.
25:11
That is a classic web part. It separates the business logic from the UI and the user interactions.
25:16
The next one is MVP. Um, it's um involved evaluation of MVC, MVP and stand for multi-view reading model.
25:23
It is popular used in mobile and desktop application development like Android or tablet.
25:35
Klein said. The moto. This is the classic two tier architecture.
25:42
Um. This. Uh, there's not quite a clear separation between client interface and the backend in Benjamin motor system.
25:47
React to events like UI, eclipse message, the object call sync, or a reactive application.
25:59
Uh, early stage. Around this stage for Bailey Circus are the very first model.
26:10
The BC motto, highly used in the earliest stage of the designing of the system.
26:16
International football club system. Uh, in o p.
26:22
A PC Moto is um, is is quite useful.
26:32
It's a quite useful way to break down the responsibility of object oriented system.
26:37
This model helped us to structure our class diagram based on the rows rather than just the nails.
26:44
So the BCE. Each of the part, the boundary class, act as an interface between our system and the outside world.
26:51
Typically our UI, API controllers or any of the external system.
27:01
The fancy cloths and sit cloths represent up to man logic or business course things like the persistent or are central to your to out problems.
27:08
Vice like customer what products that were practice those last the initial class I based on the dictionary of obstructions most of us we
27:20
identify they orange eventually become xy cloth and that in between of those class we can consider and there's our class as a state,
27:31
as a bridge or control class. Handle the logic and coordination of user actions.
27:45
You can think of that like a fake class and manage the flow of information and a logic or trend.
27:52
Boundaries and entities. So why do we even use the.
27:59
Potter a key benefits of the BC palette as organising classes by rote are just function, or that instead of looping everything into one big class,
28:08
we clearly separate the classes that deal with interface, which is done re assess flow,
28:20
which is a control and their business logic or data, which is main, which is their attitude.
28:26
This help was one of the major principles that we thought we should follow for the next stage.
28:33
It's called a separation of concerns. How you ought to deal with business logic and logic just doesn't care about UI.
28:39
Rendering the separation makes our code easier to understand because we know way to look for different responsibilities.
28:48
It is also easier to test. We can test the control logic independently from the UI or their specific database related with that entity,
28:58
and eventually it's post them and tests while a requirement changes.
29:09
We only need to talk to one layer. That being said, Edmodo is the foundation for the scalable the ten software,
29:14
and we'll see the same ideas in more advanced products like MVC and VM or cloud architecture.
29:23
And that is the reason why we start from the VC model.
29:33
There are some benefits and benefits that you see and provide.
29:39
The first is, though, two of the responsibilities each of class has a one claim road, boundary control or entity.
29:44
Let's reduce the confusion about what a class should be doing and how parts to avoid.
29:53
Loaded. Got class. Starting from week seven, we will keep exploring different design or plantation issues.
29:57
One issue that we want to avoid is make your major outpost as a class.
30:06
Ability that we can isolate over time based on BC Potter, and help us to isolate logic and test UI independently of the UI or state or the database.
30:14
For example, we don't have made the UI to run a unit test.
30:26
Our multi logic.
30:30
Uh BC also provide us the reduced ability to add to the classes, often content business verse that are applicable across the multiple use cases.
30:34
Because they're separate from the controlled FBI.
30:46
They can be reduced slightly. Uh, for B.C. motor also helps, uh, to improve team collaboration.
30:49
A team can work in a parallel front and, um, you know, parallel way.
31:01
And this enables smoother team based development and fewer merge conflicts.
31:07
BC. Also, um prompts for notes in copper design.
31:14
We're talking about decompensation corporate education later on.
31:18
This will make our system easier to extend to inspect or swap out components, for example, replacing a UI without touching our core logic.
31:24
So that's going to be obviously our type.
31:36
An entity clause stores long lived data and a represent the core business rules or concepts.
31:41
These are often the classes that map to tables in a database, but more importantly, they occur in a minute of the business logic.
31:49
And so once we're starting, identify or gather the entities from the dictionaries.
32:04
Those are typically nouns in our requirements. For example, use as product orders for entity class are not.
32:10
Sometimes they're not. Yes, but they're typically nouns from our guests or the dictionary.
32:19
Um. The anti class persists across time.
32:28
For example, on user objects, um lives on a system even if that user is not logged in.
32:32
They should be designed to capture and storage that I cross.
32:39


## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 4 of 8

Multiple use case. Well use the store type entity to represent the entity class.
32:43
Last week, if you remember what we talked about class diagram there are different type of the store type, including enum abstractions.
32:53
We apply the entity inside the store type to represent.
33:01
The Entity Clause. So while we we've read through the requirements, if you spot nouns, the caravan and data that early one specific interactions,
33:06
we're likely looking at that and t-cross most closely identified on the first draft by the dictionary.
33:19
They all actually classes. Next part is the boundary class.
33:26
The boundary class represent the interface between the system.
33:31
And the external world. This includes anything that connects the system to the user, to the devices or other systems.
33:36
We can think of the broader class as a service layer that handles inputs and outputs in practical um.
33:46
It could be a UI screen, a web, or even a sensor handle the effects of the AI or system.
33:55
For example, um, the UI or the boundary class should be located form booking page UI sensory input handler.
34:04
Those classes scattered user input, display output and pass data into the control layer.
34:13
They don't make the session themselves similar to the edge class and use a boundary.
34:19
Put the boundary inside the stereotype to represent this type of class.
34:25
Take, um, a real world example. If we think of the system like a restaurant,
34:32
a boundary classes will be issued as or the weights that they interact with cosmos that they don't cook or manage or they don't cook, um, at all.
34:38
The only delete the subtree and they don't even manage the inventory.
34:50
They just passed information between the customer and a kitchen.
34:55
All right. Next question. Not not next next slides.
35:04
The final part is our control clause. So what is control clause a control clause.
35:07
Manage the flow of the data between the boundary and add two layers.
35:14
It coordinates the logics and the decision maker that doesn't store any of the long term data.
35:20
Uh, it handles the behaviours and rules of the system.
35:31
For example, what happens when user clicks hook?
35:34
Now the logic slaves in the control class, for example, e-payment processes that,
35:37
uh, will keep all those login managers of those to be, um, a controller.
35:44
This controls those controls, how the inputs are interpreted and direct interaction with the backend or our entity class.
35:51
Similar to the previous um so tightly put the control inside the stereotyped.
36:01
So we can't. We can thank the restaurant.
36:11
Um, it's a boundary class. All the way stops and the entity classes are the kitchen inventory.
36:14
Then the control classes are the restaurant managers coordinating orders, making decisions and keep things flowing.
36:22
All right. So before moving on to the detail class diagram, do I have any questions for the um.
36:33
System architect part is at about the BC model.
36:41
There's a question hasn't asked in a session or question.
36:50
I don't see any questions here. Yeah.
36:55
Can you speak to the. Okay. It was about the late summation penalty.
37:06
Uh, what about, like, the summation patent? Do I get a penalty if I were to submit a few minutes late?
37:44
Uh, regarding all the administrative, uh, questions, please email the brown cow.
37:50
Um, now I will, um, you will be able to help.
37:55
But in general, um. You can refer to the Monash led penalty.
38:01
Uh. Uh, late penalty.
38:05
Uh, well, how how the old university apply for the late penalty.
38:09
Let's move out. If no more questions. Let's move on to the next part.
38:19
The last segment. Last week we looked at the initial class diagram.
38:22
Um, um, um, the initial course, I think our main goals, uh,
38:28
main goal is to create the Dictionary of Abstractions and extracted most of the empty classes to help us understand the system better.
38:33
Before we moving down to the detailed class diagram. Let's dig into the OP design, especially how to complete our detailed class hyper.
38:44
Take the initial class diagram. Usually dropped views during the analysis stage and turn it into a designer level artefacts that developers can use.
38:54
This means designing the products in terms of the classes identified, where the find them by determined attribute formats and the data types.
39:05
Think about what type of data each attribute has and this will increase precision on the proposed and monitoring temptation.
39:18
And they're assigning the method. Every class should reflect its responsibilities.
39:28
Sake. We need to ask ourselves, what does this cost?
39:33
Nature to assign in the method that fulfilled those responsibilities.
39:37
The stage where a design analysis become old.
39:42
Designing what? Moving from what the system must do to the next state.
39:46
How the system would do it. Examples for the sorry for the attributes parts.
39:51
So how to add the attribute or access modifiers for their notation?
39:59
Specific annotations were okay about this uh, last week.
40:06
Yeah. Let's talk about from oh designing uh from uh uh uh.
40:10
Design designing perspective. How do I identify the attributes?
40:17
Again the attributes specify order type. Take the dates format as an example.
40:22
The different regions use different formats. As they use mouse they add the idea.
40:29
Europe or Australia we use a day, month or year.
40:36
We call this a different format.
40:42
Space requires ten characters, so space matters if you use is showing that if we use screen it's probably not good yet.
40:43
We could consider that data type in the programming language, which avoids ambiguity and allows validations.
40:54
So always think about the type of storage format and whether an added data type would be more reliable than using a plain text.
41:02
And the method. Now lets talk talk about assigning method to our class, the operations or behaviours that they are responsible for.
41:17
We can throw out two questions to ask the use question to ask ourself.
41:28
How to find the operations. We can start looking at the responsibilities.
41:34
Those are documented in all requirements and analysis artefacts like the use case scenarios that use assurance.
41:43
And our, um, use of case diagrams in a sequence diagram, except as for trees.
41:51
And also look at our interaction diagram. What sample?
41:59
The sequence type. Those shows how the object clapped over time and are shaped.
42:03
Uh, who is doing what? For example, who initiates what operations?
42:08
So we don't we don't really invent method out of the air.
42:15
We trace them logically from our early artefacts.
42:20
The next question we need to ask ourselves is how to decide which method to associate with which class.
42:27
Solid method to the class that has the data it needs to operate up.
42:35
This is the essence of information hiding. Only expose what is necessary at key plantation in details private.
42:40
This leads to a high cohesion with a class at a low coupling between classes.
42:51
So if there's one mind to something that's probably reminds you one to suppose of old people.
42:57
In population. Take this o or use this example to talk about to to understand what is informational highly and related to to all designing.
43:05
What is encapsulation? So just say we won't just send flowers to our to your ads in New Zealand.
43:21
We can just call the why hundred flowers and ice our order.
43:29
But do we know where the why how the virus is located?
43:33


## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 5 of 8

We don't only know the number, so we know which florist in New Zealand will actually deliver the flowers.
43:38
We probably don't either. But what matter is what the system does and not how it does it.
43:46
We want that. But eventually the final benefit as a flower is being delivered to our ad and that to our end.
43:53
That's it. Right? So the principle, is it out?
44:02
I did the internal implementation details from the caller or users and allow us to change or improve internal working,
44:06
of course, without affecting other parts of the system.
44:16
In practice, this means keep the attribute private, exposing only a public interface,
44:20
assigning responsibilities to classes based on the data ownership.
44:30
And this is all about export access. Modify.
44:35
Obsessed. Obsessed. Modify. Accessed. Modify us.
44:41
It's a bit of a recap of your previous open knowledge.
44:46
Public means everyone can accept it. Uh, access it.
44:49
Um, um. That's there. Take me as an example. You get it?
44:54
Again, I would be public by that means the other the cloud itself can access it.
44:57
Uh, the content part of the matter is going to be their setup.
45:05
Um, the protected means accessible within the class and its own subclasses.
45:10
The general useful one would design class hierarchy and want the child classes to use or extend functionality.
45:16
So the access modifier would need to apply to those attribute and method.
45:25
Some of the language, especially the language that we use in opaque Java, it's enforce the language,
45:29
uh, enforce the specified uh method or the attribute have access modifier.
45:36
In Python, those are mostly B conventions, but still important for a good design can be especially applied for all people.
45:43
Uh, OP, do you use uh accessed modifier to control the visibilities and protect internal logic to adhere the information hiding principles?
45:51
This is core to maintain ability to security and modularity.
46:02
We'll need to assign the method to class.
46:11
And this is where we apply that responsibility driven design.
46:14
Uh, mutator and accessor to each of the clos.
46:19
The mutator is the sudden. It should be private together.
46:24
First accessor which should be public. Assign the responsibility.
46:29
We assign the master to the object that has the data or responsibility to the object that wants that data.
46:35
So yeah, think about who owns that specific behaviour.
46:43
And the responsibility. Dreaming. Deciding. We can take this as an example.
46:50
Clyde says, send a message to the object O. And who is responsible for handling the request?
46:55
A C doesn't or cat really know how it happens.
47:02
This is about encapsulation. Or that information society.
47:05
And once I finish the task that we test the control to see.
47:12
So the key idea is don't put the logic in the wrong place with where the data lives and where the responsibility lost this to by following this,
47:20
that will ensure to create self understandable code and reusability and low coupling.
47:31
Data, of course. I grew up as a. What?
47:42
A detailed class diagram. What? Make it as a detail we finalise.
47:45
In conclusion, we finalise all the attribute types.
47:51
Other strings. Date. Other. Integer. Lesson method by style.
47:55
The interact interaction diagram like a sequence diagram based on your prototype.
48:01
That way you can create. We create on the first stage and our SRS at Dictionary of Abstractions.
48:07
Um, we rely on our functional requirements now, functional requirements, etc. etc. and next step um, now step.
48:14
We also need to define the our types of each class.
48:24
Uh, our project, the BCA is the most suitable, uh, model for our project.
48:28
We applied boundary control and NC uh models to actual detail class and or create the entire.
48:36
We need to keep the asset classes as simple as possible.
48:47
We don't want to overload them with logic and for overloading the entity class,
48:51
that will leading some design issues that we'll talk about in the next section.
48:57
And with only one reason to change the class solid principle.
49:03
Sorry for the solid principle. Uh, or we'll all talk about the solid [INAUDIBLE] pot, which is, uh,
49:13
one reason to change for class is to follow up the single responsibility principles.
49:19
So following this, there's a set notation for what should be included in each of the detail class diagram.
49:27
So before moving on to a have questions or anything I want to revisit.
49:49
I'm going through again on the previous section. So.
49:54
We leave out the getters and setters in our class diagram, um, under which um stage.
50:01
Stay height weeks. What stage?
50:46
I were assigned to the seller's errors.
50:49
Eventually for the eventually on the data on the initial cluster.
50:55
I grew up in the stage. At this stage, uh, our main focus is to extract the of the, um, the entity or the business logic from our requirements.
51:01
And so just, uh, to help us to understand the system better.
51:12
So at this stage, the method, no matter gather or seven or any of this, the method is not required or we couldn't really figure out at earlier stage.
51:17
But by going through the, uh, design it again.
51:29
Again, uh, on the previous sections we're talk about how do I identify method and how do I assign a method,
51:32
and eventually would need to assign all the method to the classes.
51:39
Yeah. Uh, and after, um.
51:55
After I identify, uh, attributes and the classes first, then following the,
51:58
the the, uh, the steps I, we talk about, we need to identify the access modifier.
52:07
We need to identify each of the method. So select answer yes or the method should be identified.
52:15
So I hope that helps. Um. Thanks, John.
52:33
And the other two that involved doing this.
52:37
Um, you ask questions.
52:41
Uh, hopefully that will help you to understand what should be included in policy in different stages before moving down to the very last part.
52:43
Let's take a quick five minutes break. And if you have any questions, feel free to, uh, pop into the sections or chat with each other.
52:55
Chat box. All right, let's moving down to the final section of this slide.
53:05
It's about designing infrastructure engineering. Um, so software architects actually do one day face design issues, which happens all the time.
56:29
But design issues echoes to the subproblems in large scale software architect.
56:52
We rarely solve a single big designing problem is that we break it down into smaller subproblems.
56:58
This might be things like choosing a communication or course, designing our authentications, or deciding how to structure our database access layers.
57:07
Decision making process inside of the decision making process.
57:19
Each of the subproblems has multiple design options.
57:25
For example, alternative solutions. The architect must evaluate each options and make a decision.
57:29
Designing decision. Selecting the best fit solutions.
57:37
This process of navigating the decision space is what defines the architecture thinking.
57:42
So on a diagram. This problem space is divided into issue one and issue two.
57:49
For each of the issues we explored the designing alternatives.
57:55
And then a final goal is to reach a drawing decision box the optimal solutions.
57:59


## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 6 of 8

Okay. All the main issues will look through, um, for our design and this by looking through the design for different components for the class diagram,
58:06
even for your sequence diagrams, that will help you to reduce the complexity of the system and to present some designing for this, uh, prevents some.
58:17
Bat cult experience and to lead into it, that design, it's hard to lead into a bat project.
58:31
They are generally, uh, those that uh, different designing aspires or decisions for.
58:40
Look at us keep it simple, which is called kiss the compensations and will also back only through their competent level,
58:46
location level, and whether they have a circular dependencies to help us to refine our design, to guide us to a better interpretation.
58:56
First, we'll talk about a first. Um. Uh, design in principle.
59:08
You know, kiss doesn't mean lazy or minimal.
59:14
It means, um, intentionally simplicity.
59:17
The goal is to design a system that are easy to understand, easy to maintain, and easy to scale.
59:22
But this is important to simplicity. Takes that effort.
59:28
It's not automatic. We need hard work and experience differently to simplify a messy reality into something clean.
59:33
Uh, we see on the left side here, we see, um, a tangled mess up the boxes and errors.
59:44
This means there's no claim model, no separation of concerns, and probably tight coupling and four obstructions.
59:52
This connected one reflects what happens. One design in a skipped ad code.
1:00:01
Just growing and not about. On the bright side, the same or function analogy is more acute with a claim with a proposed for connections.
1:00:06
Each class has a claim by each class by a single row,
1:00:19
and follows the single responsibility principle, which is the first ask for the solid principles.
1:00:24
This structure makes it easier to test. Make it easier to refactor and hand over to future developers.
1:00:33
The next design principle is about decompensation.
1:00:43
So what is decompensation? Decomposition means breaking our system down into dependent smaller parts, often called a subsystem or modules.
1:00:47
This is essentially where our system got too large to manage as a single unit.
1:00:59
Why do we need to decompose? Smaller components are easier to understand.
1:01:06
Instead of the one giant. The job instead of the one John Chunk will have to.
1:01:13
You'll have to focus. Manafort will have focussed on Manafort much of.
1:01:21
And by decomposition it's easier to change or replace parts if one module changes.
1:01:27
For example, with this bias stock, others don't necessarily break.
1:01:34
And by decompensation. It's easier for us to support the team collaboration, multiple deaths or test.
1:01:40
Our teams can work in parallel without stabbing.
1:01:48
Oh. On this diagram.
1:01:52
For example, the VK is analogue sprayed in brakes.
1:01:55
Uh carb. Sorry.
1:01:59
This diagram shows the V code as a card system under here each car is composed by the body.
1:02:02
They're electronics and that power trains.
1:02:10
And each of this can be read. Designing or designed can be tested and McKenna independently.
1:02:15
Otherwise set aside the diagram. Uh, on this, uh, we, um, this is how we can decompensated a soft subway.
1:02:23
A typical software system decomposed into, for example,
1:02:33
invention management system as their main system and their inventory search the stock module and the supplier and distributor stock budget.
1:02:38
We can replace any of the major, for example, the sliced stock model with the modifying and the of the test.
1:02:50
So a key idea for our projects to think in markets that we talk about, a BCC module will help us to decompose that system.
1:02:59
Uh, it's decompose your design. We use the decompensation, we try to come and post the system to assign a team responsibilities.
1:03:12
So we choose that dependency. Um, dependency that I've made to reduce the dependencies.
1:03:24
Um, uh, tangled with each other as we showed, um, previous slides.
1:03:32
And it will help us to build a scalable system.
1:03:38
The user story is also a good tool to help us to decompose the system into a small part.
1:03:44
And later on by having a good artefact, by having decomposed system artefacts will help us to collect by using the kit,
1:03:52
but it hardly any of the gate up and down will be easier for us to manage the bridge to manage the merge request.
1:04:01
Uh, next true part is about coupling and cohesion.
1:04:11
Coupling is a measure of. Interdependency between modules and components.
1:04:17
It tells us how tightly connected different parts of our system are.
1:04:24
Second plane of, um. There's Taiwan.
1:04:32
I coupling of this diagram here it shows.
1:04:38
Each of the modules are overly dependent on each other.
1:04:42
If we compare to this. And the any of the changes in one major.
1:04:48
Might break or break into others.
1:04:58
And if the diagram shows in this way, eventually starting from station, that will make testing, debugging and reusability much harder.
1:05:02
This shows in node coupling that when aiming to update the model, it has minimal advances.
1:05:12
Each module can function more independently.
1:05:20
They are easy to test, modify, and scale. Use low coupling as a rule of thumb in our design decision.
1:05:24
We can try to use a question to ask us and this module be change without affecting others.
1:05:34
For example, if this being changed, does this affect this module being affect if this design if this one module being changed?
1:05:42
This module is definitely affect which one to also ask.
1:05:51
Our questions can be used in this module.
1:05:55
In other project. If we try to move this module out from our system.
1:05:59
This will have a minimal impact.
1:06:08
Maybe only this won't just be impact, but if we try to move this module out based out, this design of the module would be.
1:06:10
So. So low coupling often goes hand-in-hand with cycloaddition.
1:06:21
Which we'll talk about next. Um, your last week's, uh, bisection practice.
1:06:28
We have our first draft of initial class diagram of your student enrolment system.
1:06:33
We mainly last week, we mainly focus on the dictionaries of abstractions and about their energy costs and their basic relationships.
1:06:39
Now, if we can refer back to your week for a place I should practice identify, is there any sign copy issued already exist in your.
1:06:51
Practice in the student enrolment system.
1:07:04
If at this stage we haven't assigned the method into them, we haven't assigned the data type access modifier into them.
1:07:08
If they are already complete, issues exist.
1:07:16
It's better to try to resolve at the earliest stage rather than later stage as a later stage.
1:07:21
After we assign all the method and after we started patient.
1:07:27
What? Well, there were definitely more and more relationships shows up and eventually it might lead to a very high coupling.
1:07:33
And, um, not designing. All right.
1:07:42


## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 7 of 8

Next. They are siblings. Coupling and cohesion.
1:07:46
All this talk about copy and paste tradition means how closely related the rest of the single module are.
1:07:51
Think of it as how bouquets uh uh or a how focussed each class or the component is.
1:08:01
This is a tricky issue that all the matter and data with one motor are working towards one common goal,
1:08:12
and the mojo does one thing well and the only thing.
1:08:22
It's easier to understand. Go off the market, post you on this message.
1:08:26
You understand it's easier to maintain and reduce. And the model does lots of unrelated things and they've done it.
1:08:33
Um. They don't have cool relationship with each other and it becomes harder to test, debug.
1:08:42
And a skill looks like a, uh. And.
1:08:51
If we try to find one thing, Tom. For example,
1:08:56
why don't you find once the second method operations by high to ensure it's easy to
1:09:00
find throughout the fact that what's easy to identify inside one what you like.
1:09:06
By going through this, it's hard to go. What class represent?
1:09:11
What? The first easy way to look through their cohesion is in P by following that single responsibility.
1:09:16
We try to achieve the um application by.
1:09:25
Fulfil the mission of each of the classes.
1:09:33
Let the class to perform their own responsibility.
1:09:37
A high complication class is like a specialist dedicated email sender.
1:09:42
The email sender perform all the email sender responsibilities.
1:09:48
But a low cohesion clause is like a confused intent.
1:09:54
I would like half, um, tax calculator, half decent tracker.
1:09:58
Soph. Um, to make her more or less just a lot of responsibilities, but does not perform a specific responsibility.
1:10:04
So, um, voiced the condition, a copy editor here.
1:10:14
So we're always trying to lower the coupling of the system, and we're always trying to, um, increase the total user waste in the module.
1:10:19
And here at this stage it's easier, or it's quite obvious to identify the coupling issues, as the coupling issues exist in between classes,
1:10:32
but not tradition issues at this stage where it's probably not that obvious to start out,
1:10:45
but look at the attribute identifier that state instead of the relationship in between class would help you to,
1:10:53
uh, draft or gave you an idea of what clinician level of your current class.
1:11:01
Once we start in temptation. Once we building up your method and attribute.
1:11:09
Once we have you code implementation base, it's way more easier useful to identify whether they are traditional agents for specific
1:11:14
different degree of cohesion and cooperates with to the week five additional waiting.
1:11:25
In the apply session. Not apply session. Sorry. In the lecture section.
1:11:31
The slides will provide you different levels of cohesion with a code example and different level of coupling with code example as well.
1:11:37
The next of final design issues we'll talk about at.
1:11:51
It's one of the most common based on issue. And this design issue is very easy to identify as cause.
1:11:55
Circular dependency. Circular dependency always generally often occurs while class A depends on class B,
1:12:03
and class B also depends on class A, either directly or indirectly.
1:12:12
And basically the flows dependency from looks like a look.
1:12:17
If, um, refer to your wakeful session practice on this channel.
1:12:26
This session. Um, if there is circular dependencies, it should be very easy to identify.
1:12:30
Why do we need to avoid circular dependency?
1:12:39
Because it breaks the principle of decompensation, which we just, uh, which by decomposition will help us to modularise a system.
1:12:43
And if this cycle of dependency exist, a hard for us to test independently, similar to the coupling issues.
1:12:56
If we want to test out this one specific market because of the dependency circle with each other, it is a.
1:13:06
There's no way to perform a single unit test in one module.
1:13:15
And it's also because of that I'm not.
1:13:19
Decomposed and it's difficult to maintain or extend that also.
1:13:24
Circular dependencies often lead to all the design issues that were talked about in previous sections.
1:13:29
Title colonies. And, um, about the prohibition issues.
1:13:37
The design. And, um, the rules here are, for example, the coal police must.
1:13:43
Alice must depend on colours, not the other way around.
1:13:52
Solid despite. If we relate the circular to circular dependency.
1:13:57
Why the object oriented programming?
1:14:06
So I suppose low level modules should not reach up to the chain to call higher level modules.
1:14:10
This is the solid. The D stand for dependency inversion.
1:14:19
So the quick fix of the cycle dependency is to introduce abstraction layers or interface.
1:14:26
Um. So for the last break, we'll talk about they are different types of Stuart.
1:14:38
There's also some other Stuart type or use abstractions.
1:14:44
It's inside the inheritance. Uh, in the inheritance we have.
1:14:48
Um, basic inheritance. And I, uh, highly abstract of the hard as obstruction layers, which is to obstruct us and the realisation it's another.
1:14:55
Relationship that we use to highly, uh, extract the layers.
1:15:11
We also fix through dependencies, but considering the interface.
1:15:16
That is your next stage. Implementation stage. Or your detailed class diagram.
1:15:20
All right. The very last part of the design issues, the old Pete,
1:15:28
tell us some of the old key principles help us to solve some of the current design issues that exist or is likely to happen.
1:15:33
One principles of this um, the OPI or the may the go to principles of OPI.
1:15:44
How posture solve some of the designing issues that could, uh arise.
1:15:51
It's a solid principles. Um, everyone from our units should already have, um, the old pin knowledge.
1:15:59
So we'll just do a quick recap of what is solid principles as a single responsibility principle.
1:16:07
A class should only have one and only one reason to change.
1:16:14
Um, this class. In practice, we don't overload class with unrelated functions.
1:16:20
The open class principle started this by follow up the single responsibilities that will help us to follow,
1:16:29
um, to provide a high commission within the module.
1:16:36
By following of open closed principles. Open close principle means wish.
1:16:42
Um, it's, uh uh, it should be about, uh, it should be easy to extend the behaviour without modify existing.
1:16:48
Hope so. Think about all the design and the earliest stage.
1:16:58
Identify this one way. It's core is a relationship by use in that it will help us to reduce the complexity and also help
1:17:02
us to identify a module that easy to extend the close modifier by going through by following up,
1:17:10
open, close, principaux or easy to help us identify any of the coupling issues.
1:17:19
Liskov substitution press post. Um. So this list of substitution principle in Java, it's very hard to break down.


## Week 6 | Transcripts

**Source:** `Week6\W6 Lecture Transcript.md`

**Unit:** Transcript chunk 8 of 8

1:17:27
Uh, we don't have to go into details of specific this.
1:17:37
Suppose. The interface. Segregation means, uh, fewer, smaller rows, specific interface over large.
1:17:41
We, uh, we prefer a smaller row specific interface of, uh, rather than a large general proposed ones by following up interface segregation.
1:17:51
That will help us to solve some of the, uh, decompensation, uh,
1:18:01
problem maps to help us to follow up the design decomposition, I suppose, and also to help us to keep it simple of case.
1:18:07
And also to help us to solve the circular dependencies.
1:18:19
The last part is dependency inversion principles. Dependency inversion principle.
1:18:24
Means um depends on the abstractions, not their concrete implementations, which is high level shift patterns.
1:18:28
Low level, low level shouldn't depends on the high level use interfaces or chart class to decomposed components.
1:18:36
Um by following up the dependency inversion principles for help us to solve the cycle of
1:18:46
dependencies that also help us to improve the creation and also help us to decompose the system.
1:18:52
Okay to summarise this work the finer parts of designing an architect.
1:19:04
The first part would talk about what a sequence diagram and how the importance or what the definition of each of the notation for sequence diagrams.
1:19:10
For your session, you will have time a chance to practice.
1:19:21
You have a scenario for each worker s group to practice the sequence diagram on a specific project, a specific set up scenario.
1:19:24
We're talking about some of the architect part, and also we talk about the main order bases that we use for our project.
1:19:35
As a beginner software engineer, we talk about fully armed by the by the help of the designing audience or architect partners.
1:19:46
So this will shape the class into a detailed class diagram and eventually guide us through the implementation.
1:19:57
And so going through some of the design issues that will be easier to support out in our different artefacts specific for
1:20:05
the detailed class diagram or sorry initial class diagram details class diagram and by following our P design principles.
1:20:15
All these principles eventually, on the implementation stage, will help us to refine design,
1:20:24
to simplify out implementations, to guide us through how to provide a better implementation structure.
1:20:29
Okay. That's, um, concludes everything for this week's.


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 1 of 14

00:04 Okay. Hi everyone. Welcome to FIT 5136
00:08 

00:08 again. Uh this is week seven. Uh today
00:11 

00:11 I'm going to talk about the introduction
00:13 

00:13 to software quality assurance and
00:15 

00:15 testing. Um
00:19 

00:19 one second. Yep.
00:22 

00:22 Let me share.
00:25 

00:25 One second.
00:31 

00:31 I I think um in the past few weeks we
00:34 

00:34 have already talked about the
00:35 

00:35 requirement engineering you have already
00:37 

00:37 you know analyze the requirement let's
00:39 

00:39 say that you already start developing
00:41 

00:41 the software system right but then the
00:43 

00:43 next question is that how do you know
00:46 

00:46 that whatever you develop is actually
00:48 

00:48 correct right so that means that's uh
00:50 

00:50 really about the functionality
00:52 

00:52 correctness okay but in addition to that
00:56 

00:56 uh there are also other quality
00:57 

00:57 attributes as well like whether the
00:59 

00:59 software is actually usable or not,
01:02 

01:02 whether it is a user friendly or not,
01:04 

01:04 whether it is reliable or not. You know,
01:06 

01:06 let's think about when you use one
01:09 

01:09 calculator application, but it takes
01:11 

01:11 like one hour to get the answer. Right?
01:13 

01:13 So, it's not really efficient and
01:15 

01:15 effective. The performance of the
01:17 

01:17 software system is not quite right.
01:18 

01:18 Right? So that's why you know
01:22 

01:22 as part of the uh uh SQA and the
01:24 

01:24 software testing here uh we want to you
01:27 

01:27 know there are different quality
01:29 

01:29 attributes that we need to consider and
01:30 

01:30 we we going to learn about that. Okay.
01:33 

01:33 So by the end of this session okay you
01:35 

01:35 should be able to understand the
01:36 

01:36 importance of the software quality okay
01:39 

01:39 and what are the different uh quality
01:41 

01:41 attributes as well and what exactly is
01:44 

01:44 the software quality assurance. Okay,
01:45 

01:45 that what is the concept behind
01:48 

01:48 and what is the software testing? How
01:51 

01:51 should we test the software system?
01:53 

01:53 There are different types of the
01:54 

01:54 software testing as well. So, we're
01:55 

01:55 going to go through that as well. All
01:57 

01:57 right. And yeah, different uh SQ and the
01:60 

01:60 testing approaches. Yeah. So, that's the
02:02 

02:02 point um you know um software quality
02:06 

02:06 and uh and testing right. So, what
02:08 

02:08 exactly it is? Okay. First of all, that
02:11 

02:11 everyone should know is that software
02:13 

02:13 quality cannot be compromised. Okay, we
02:16 

02:16 develop software system but if the
02:19 

02:19 quality is very poor then no one will
02:22 

02:22 use the that that software. Okay, so
02:24 

02:24 that's why quality cannot be compromised
02:26 

02:26 at all at all. It should be safe and
02:28 

02:28 secure. It should be reliable. It should
02:30 

02:30 be usable because we spend lots of time
02:33 

02:33 developing that kind of software
02:34 

02:34 already. All right. So, but in terms of
02:37 

02:37 the definition, right? Well, what does
02:39 

02:39 it mean? software equity okay by
02:41 

02:41 definition it's the the degree to which
02:44 

02:44 a product or process meets the
02:46 

02:46 requirement again it's not just only the
02:48 

02:48 product okay I want to emphasize that
02:50 

02:50 software quality is about both the
02:52 

02:52 product and the process process means
02:55 

02:55 software development process if the
02:57 

02:57 software development process is not uh
02:60 

02:60 high quality then you know the product
03:02 

03:02 will be very bad anyway by nature okay
03:06 

03:06 so software quality basically it is a
03:08 

03:08 broad term okay it can represent several
03:10 

03:10 quality attributes like uh reliability,
03:13 

03:13 dependability, correctness, security,
03:15 

03:15 that kind of thing. Okay. And software
03:18 

03:18 testing basically it is a technique okay
03:21 

03:21 uh to find the software bus or false
03:23 

03:23 okay in the software system. And
03:25 

03:25 software quality is uh actually everyone
03:28 

03:28 responsibility. We are in the software
03:30 

03:30 development team. So to uh make sure
03:33 

03:33 that software is of high quality is not
03:35 

03:35 just about the software tester but it
03:37 

03:37 should be the whole team responsibility.
03:40 

03:40 All right that means you know it should
03:42 

03:42 start from the requirement engineering
03:44 

03:44 right requirement engineer elicit the
03:45 

03:45 requirement they need to think about
03:47 

03:47 okay whether the the requirement that
03:50 

03:50 they write in the document whatsoever is
03:52 

03:52 actually ref will lead to the high
03:55 

03:55 quality software system or not. Okay. Uh
03:58 

03:58 yeah. So uh it's a whole team
04:00 

04:00 responsibility.
04:07 

04:07 Yeah. Because you know um as you can see
04:10 

04:10 that um some box uh actually cost like
04:14 

04:14 $2.84 trillion dollars globally. Okay.
04:17 

04:17 There's a news everywhere.
04:20 

04:20 uh you know there's a lots of report you
04:22 

04:22 know that shows uh it can cost like up
04:24 

04:24 to 59 billions annually in the US or 29
04:28 

04:28 billions annually for Australia right
04:30 

04:30 and you know there are lots of case
04:32 

04:32 study uh in the past uh for example
04:36 

04:36 Track 25 this is basically is like radio
04:39 

04:39 therapy okay there's a bug in the
04:42 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 2 of 14

04:42 machine and then it just provide
04:44 

04:44 overdose to the patient and what will
04:46 

04:46 happen people die okay
04:49 

04:49 uh probably there is a bug in the rocket
04:52 

04:52 system that kind of thing and then later
04:54 

04:54 on that rocket was fell okay in the air
04:57 

04:57 that kind of thing. Okay. And think
04:60 

04:60 about you go to wbert right and then
05:02 

05:02 somewhere somehow the the the what is
05:06 

05:06 that the um the the the checkout uh
05:08 

05:08 system that kind of thing was uh out of
05:11 

05:11 order because of a bug right and then
05:13 

05:13 can you buy some stuff uh to eat at home
05:15 

05:15 or not? No. Right. So everyone will be
05:18 

05:18 hungry that kind of thing. Okay. Some
05:20 

05:20 other news uh like you know hospital
05:23 

05:23 medication software likely to kill
05:24 

05:24 patient within month. Okay. So
05:29 

05:29 this one I think it is quite similar to
05:31 

05:31 the previous one where you know uh the
05:34 

05:34 software might just you know provide the
05:36 

05:36 overdose prescription to the patient
05:39 

05:39 that kind of thing. Okay.
05:41 

05:41 Uh common bank credit cards and loans
05:44 

05:44 disappear in online banking outage.
05:46 

05:46 Let's say one day you want to use a
05:48 

05:48 credit card, pay the credit card
05:49 

05:49 whatsoever, right? And then it
05:51 

05:51 disappear. Okay, how can you actually
05:53 

05:53 access that money, right? So, uh you
05:56 

05:56 know that's why a failure to eliminate
05:60 

05:60 the defects in safety critical system
06:02 

06:02 could result in serious injury to
06:03 

06:03 people. People die, okay? Overdose,
06:06 

06:06 threat to life, death and the disaster.
06:08 

06:08 Okay. So, it's quite serious. That's why
06:11 

06:11 um we need to test the software system
06:13 

06:13 like you know exhaustively. Okay.
06:16 

06:16 Yeah. But you know it's not that easy at
06:19 

06:19 all because uh nowadays software evolves
06:22 

06:22 extremely fast right because uh you know
06:25 

06:25 think about uh OpenStack uh project
06:27 

06:27 Ubuntu operating system uh Mozilla
06:30 

06:30 Firefox, Facebook, Netflix whatsoever
06:33 

06:33 you name it, Tik Tok. Okay. So this kind
06:36 

06:36 of software system is written in
06:37 

06:37 multiple languages by many people over a
06:40 

06:40 long period of time in order to fix the
06:43 

06:43 bug, develop the new features, improve
06:45 

06:45 the code quality, refactoring, uh
06:47 

06:47 improve the maintenance, that kind of
06:49 

06:49 thing. Okay, think about Google, okay,
06:51 

06:51 they found that 50% of the Google
06:54 

06:54 codebase, okay, codebase like the the
06:57 

06:57 repository, G repository, it is actually
06:60 

07:00 change every month, right? So that's
07:02 

07:02 huge. Okay, there are lots of volatile
07:05 

07:05 or dynamics uh within the uh Google
07:08 

07:08 codebase. Okay, same to the window 8 uh
07:11 

07:11 Microsoft as well. They said it involves
07:13 

07:13 100,000 code changes just for one
07:16 

07:16 Microsoft window. Okay.
07:19 

07:19 And right now software is released
07:21 

07:21 faster at a massive scale like OpenStack
07:24 

07:24 release every six month. Ubuntu release
07:26 

07:26 every six month, Firefox release every
07:28 

07:28 six week or Facebook or or Tik Tok or
07:32 

07:32 you know Twitter X whatsoever they may
07:35 

07:35 release every day. Okay, new features.
07:37 

07:37 Okay. So the key question as a software
07:40 

07:40 engineers right how to effective
07:42 

07:42 effectively and efficiently assure the
07:45 

07:45 quality of the software system at the
07:47 

07:47 lowest operational cost at the lowest
07:50 

07:50 operational cost is that we cannot just
07:52 

07:52 test the software system forever right
07:54 

07:54 it's too expensive we need to release
07:56 

07:56 the software tomorrow how can we make
07:59 

07:59 sure that we actually test only one
08:01 

08:01 particular you know part of the software
08:03 

08:03 system but actually can confirm you know
08:06 

08:06 whether there will be baky in the future
08:08 

08:08 or not. Okay.
08:11 

08:11 So that's why you know uh as part of the
08:14 

08:14 software engineering uh there is a
08:16 

08:16 process called software quality
08:18 

08:18 assurance uh which is a set of activity
08:21 

08:21 or processes aimed at ensuring the
08:23 

08:23 software products meet specified quality
08:25 

08:25 standard okay and fulfill customer
08:28 

08:28 expectation as well. So the three uh
08:31 

08:31 three goals of the SQA okay software
08:34 

08:34 quality assurance we should focus on
08:36 

08:36 both okay product okay make sure that
08:38 

08:38 the product is of high quality make sure
08:40 

08:40 that the process is actually uh
08:43 

08:43 efficient as well okay and ensure that
08:45 

08:45 the QA of the product and process is
08:48 

08:48 also sufficient quality so we look at
08:50 

08:50 the triangle right okay both the product
08:53 

08:53 and the process make sense and then the
08:56 

08:56 next question here is that who actually
08:59 

08:59 cares about you know software quality.
09:01 

09:01 Okay. Um when we develop the software
09:04 

09:04 system basically we want to turn the
09:06 

09:06 ideas into the software the tangible
09:09 

09:09 products. Okay. Which involve you know
09:11 

09:11 software development team the end users
09:14 

09:14 the client sponsor who actually pay us
09:17 

09:17 right so these people actually care


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 3 of 14

09:20 

09:20 about the software quality the most
09:22 

09:22 because they are the main stakeholders
09:23 

09:23 of the software system. Does it make
09:25 

09:25 sense? Yeah.
09:28 

09:28 Okay. But when we talk about you know
09:30 

09:30 software quality, right? So what does it
09:33 

09:33 mean here? It's about the degree of
09:35 

09:35 conformance to explicit or implicit
09:38 

09:38 requirement and expectation. All right?
09:41 

09:41 Think about when we develop the software
09:43 

09:43 system. Okay? There are different parts
09:46 

09:46 involved like process and the product.
09:48 

09:48 Does it make sense? Okay. So when we
09:51 

09:51 talk about the software quality, we
09:53 

09:53 should look into the triangle here.
09:55 

09:55 First whether uh the functionality of
09:58 

09:58 the software system is actually of high
09:60 

10:00 quality or not. So we can call it
10:02 

10:02 functional quality. It means that
10:04 

10:04 whether the software product or the
10:06 

10:06 software system that we develop right
10:09 

10:09 actually meet the specify requirement or
10:11 

10:11 not. Okay. Imagine that all the past few
10:14 

10:14 weeks we talk about software requirement
10:16 

10:16 specification right and then when we
10:19 

10:19 develop the software system. Okay. Let's
10:21 

10:21 say we're going to develop a calculator
10:24 

10:24 application with the addition function.
10:26 

10:26 Okay, a plus b. But let's say if we
10:29 

10:29 develop a minus b instead, right? So it
10:32 

10:32 doesn't align with the requirement. But
10:33 

10:33 the key question is that how can we test
10:36 

10:36 it? Okay, so meeting the uh specified
10:39 

10:39 requirement is one thing. Okay, that's a
10:41 

10:41 functional quality.
10:43 

10:43 We should also look into the uh fun uh
10:46 

10:46 structural quality as well. Structural
10:48 

10:48 quality it means that whether the
10:49 

10:49 software is easy to maintain or not
10:51 

10:51 right whether it is uh of high uh uh
10:55 

10:55 with a high security aspect or not okay
10:58 

10:58 highly secure lock in credential I keep
11:00 

11:00 secret that kind of thing okay and we
11:03 

11:03 want to look into whether the process is
11:05 

11:05 actually you know of high quality or not
11:08 

11:08 okay otherwise if the process is not of
11:10 

11:10 high quality then we may you know
11:13 

11:13 deliver uh the software we may have like
11:16 

11:16 project delay or over the budget that
11:18 

11:18 kind of thing. Okay. When we talk about
11:20 

11:20 the software quality, it is actually the
11:23 

11:23 same thing as you know thinking about uh
11:26 

11:26 construct a house. Okay. When you want
11:28 

11:28 to construct a house, you want to check
11:30 

11:30 whether the house has the same bedrooms,
11:33 

11:33 bathrooms as written in the requirement
11:36 

11:36 or not. Whether the house is actually
11:38 

11:38 actually, you know, structural of high
11:40 

11:40 quality or not, stable, strong, solid,
11:43 

11:43 right? and the process of building the
11:45 

11:45 house would that lead to some delay or
11:47 

11:47 not. Right? So that's why we call it
11:50 

11:50 software engineering which is we borrow
11:52 

11:52 the engineering discipline from let's
11:54 

11:54 yeah from engineering to the software
11:56 

11:56 development project. Okay. So that's why
11:59 

11:59 we call software engineering. Make sense
12:01 

12:01 everyone? All right. Um that's the
12:04 

12:04 quality pyramid of the software
12:05 

12:05 development. Okay. And in addition to
12:09 

12:09 that okay when we talk about the uh
12:12 

12:12 software quality okay there are four
12:14 

12:14 main components uh that we need to
12:17 

12:17 manage okay first is the quality
12:20 

12:20 planning okay it's about the process for
12:23 

12:23 identifying which quality standard are
12:25 

12:25 relevant to the product and determine
12:28 

12:28 okay the procedure and techniques to to
12:30 

12:30 satisfy them okay that's a quality
12:32 

12:32 planning quality assurance is about the
12:34 

12:34 process of managing software quality
12:36 

12:36 it's a set of activities. Okay, like
12:39 

12:39 software testing and things like that.
12:42 

12:42 Quality planning, you want to plan what
12:45 

12:45 do you want to consider as uh you know
12:47 

12:47 quality attributes within the software
12:49 

12:49 project. Assurance is the process or
12:52 

12:52 activities to assure that the software
12:55 

12:55 system is of high quality. Okay. And
12:58 

12:58 then you want to control. Okay. Once you
13:00 

13:00 develop the software system, you want to
13:02 

13:02 have the QC process to control whether
13:06 

13:06 you know over time whether the product
13:08 

13:08 is actually of high quality or not.
13:11 

13:11 Okay, but it's not just that. Okay, in
13:15 

13:15 the future we want to actually improve
13:17 

13:17 the product as well. Okay, that's why
13:20 

13:20 they call quality improvement plan.
13:22 

13:22 Okay, for example, over the past let's
13:25 

13:25 think about we talk about you know beta
13:28 

13:28 release. Okay, things like that. We have
13:30 

13:30 lots of releases. Let's say release one
13:33 

13:33 and uh version one and version two.
13:36 

13:36 Version one after we release the
13:37 

13:37 software project, right? Software
13:39 

13:39 system. We know that these are the areas
13:41 

13:41 of the bug. These are the things that
13:43 

13:43 have lots of issues. So you can you know
13:46 

13:46 do some reflection and then collect that
13:49 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 4 of 14

13:49 uh insight as part of the you know
13:51 

13:51 quality improvement plan so that in the
13:54 

13:54 next release we can avoid that. Okay. We
13:56 

13:56 know that yeah over the past uh releases
14:00 

14:00 um we have you know junior developers
14:03 

14:03 involved in the software system that
14:04 

14:04 lead to lots of uh bugs and whatsoever.
14:07 

14:07 So in the future we can develop quality
14:09 

14:09 improvement plan where uh any of the
14:12 

14:12 code changes should have you know at
14:14 

14:14 least one senior developers or senior
14:16 

14:16 software engineers to review the code.
14:18 

14:18 Okay, that's a quality improvement plan.
14:21 

14:21 Yeah, make sense. Okay. Um and then the
14:26 

14:26 next step is uh I think we're going to
14:28 

14:28 go through one by one what does it mean
14:30 

14:30 by the planning okay first of all when
14:33 

14:33 we start uh planning about the SQA pro
14:36 

14:36 uh plan right we need to think about
14:39 

14:39 what are the quality requirements that
14:41 

14:41 we need to consider okay and what are
14:44 

14:44 the activities that we going to perform
14:46 

14:46 or proceed okay that that's about
14:49 

14:49 planning planning is about the plan
14:52 

14:52 I don't know how to explain is just plan
14:55 

14:55 you plan what are the quality
14:56 

14:56 requirements you want to consider like
14:58 

14:58 you know functional correctness and
14:60 

14:60 things like that and what are the
15:02 

15:02 activities like software testing and
15:04 

15:04 blah blah blah okay
15:06 

15:06 so the first step you need to make a
15:08 

15:08 plan and when you do the plan right you
15:10 

15:10 need to write as a document as well so
15:12 

15:12 this is what happened in the past like
15:14 

15:14 during the waterfall uh process okay
15:17 

15:17 where you develop the SQA plan document
15:21 

15:21 so the key questions uh or the main
15:23 

15:23 First purp the main purpose of this
15:25 

15:25 document is to describe you know any
15:28 

15:28 quality standard that we need to satisfy
15:30 

15:30 or not like some top organization they
15:33 

15:33 need to follow the ISO standard
15:35 

15:35 whatsoever right and who is responsible
15:38 

15:38 for the SQA activities what are the SQA
15:41 

15:41 activities that need to be performed
15:43 

15:43 it's just only the code non-code and how
15:46 

15:46 to do it you know who needs to be
15:48 

15:48 involved in the SQA activities are we
15:51 

15:51 are we going to test at the you know
15:53 

15:53 unit level integration level or system
15:56 

15:56 level or user acceptance level which
15:58 

15:58 level and how to do it. So the document
16:01 

16:01 will describe everything all right and
16:03 

16:03 how to measure the quality of the
16:04 

16:04 software system.
16:06 

16:06 So I think the first step that uh we
16:09 

16:09 need to consider as part of the SQA
16:12 

16:12 planning is okay quality requirement.
16:15 

16:15 Okay. So basically it's about quality
16:17 

16:17 attribute. What are the quality
16:19 

16:19 attributes that we need to consider
16:21 

16:21 within uh our software project. Okay. So
16:25 

16:25 we're going to follow the ISO okay
16:28 

16:28 255010
16:30 

16:30 uh that uh which is uh you know a common
16:33 

16:33 uh standard of the software quality
16:35 

16:35 attributes. Okay.
16:40 

16:40 Apologies. Yeah. So you know um in the
16:45 

16:45 past uh when we talk about elicit the
16:47 

16:47 requirement we focus on functional
16:49 

16:49 requirement and the non-functional
16:51 

16:51 requirement. Okay. Same to the quality
16:53 

16:53 attributes here. All right.
16:55 

16:55 When we um uh when we talk about the
17:00 

17:00 quality attributes, we can split into
17:03 

17:03 you know functional uh quality
17:06 

17:06 attributes. Okay. So we look into okay
17:08 

17:08 functional completeness whether we
17:11 

17:11 completely develop all of the function
17:13 

17:13 or not the feature that kind of thing.
17:16 

17:16 Functional correctness that means
17:18 

17:18 whether whatever we develop uh develop
17:21 

17:21 for each of the feature is actually
17:23 

17:23 correct or not. Let's say we talk about
17:25 

17:25 addition. Okay. A plus b. But if we
17:27 

17:27 implement a minus b, that's wrong,
17:29 

17:29 right? But how can we test that?
17:31 

17:31 Functional appropriateness. Okay.
17:33 

17:33 Something. Yeah. Whether we develop the
17:36 

17:36 function appropriately or not. Okay. But
17:39 

17:39 this is the uh functional uh quality
17:41 

17:41 attribute. Okay. But the rest here is
17:44 

17:44 the non-functional quality attribute
17:46 

17:46 where we look into the performance
17:48 

17:48 efficiency whether the you know the
17:51 

17:51 response time is actually you know in
17:53 

17:53 the acceptable range or not um resource
17:56 

17:56 utilization if the calculator
17:58 

17:58 application just you know spike the CPU
18:01 

18:01 so it doesn't work right okay um whether
18:04 

18:04 the application or the software system
18:07 

18:07 is compatible across the devices or not
18:09 

18:09 right whether the software is actually
18:12 

18:12 usable by the end user or not. Uh have
18:15 

18:15 we considered the accessibility
18:17 

18:17 features? Okay. Uh for you know elderly
18:20 

18:20 uh that kind of thing. Is it reliable?
18:23 

18:23 Okay. Is it secure? Is it maintainable?
18:26 

18:26 If tomorrow if we want to extend the
18:28 

18:28 software system is it uh uh is it
18:31 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 5 of 14

18:31 maintainable or not? Okay. Can we extend
18:33 

18:33 it? Can we reuse it? Are we developing a
18:36 

18:36 modular uh style design pattern? That's
18:39 

18:39 kind of it. Okay. uh is it portability?
18:42 

18:42 Okay, is it portable or not? All right,
18:46 

18:46 so that's the u just uh in summary when
18:50 

18:50 we talk about the quality attributes
18:52 

18:52 we're going to follow ISO C25010
18:56 

18:56 standard and it breaks down into you
18:59 

18:59 know functional quality attribute and
19:01 

19:01 the nonfunctional quality attribute.
19:04 

19:04 When we talk about the functional
19:05 

19:05 quality attribute, there's a functional
19:06 

19:06 completeness, correctness, and the
19:08 

19:08 appropri appropriateness whatsoever. And
19:10 

19:10 the rest are the non-functional quality
19:12 

19:12 attribute. All right.
19:15 

19:15 Okay. Yep. Uh I think I already
19:18 

19:18 explained everything here. Okay.
19:19 

19:19 Completeness whether you implement all
19:22 

19:22 of the features written in the uh
19:24 

19:24 requirement document or not. Whether you
19:27 

19:27 know functional correctness is about
19:28 

19:28 whether uh each of the feature is
19:30 

19:30 actually implemented correctly or not.
19:32 

19:32 Okay. And appropriateness is about you
19:35 

19:35 know the degree to which the system or
19:37 

19:37 component meets the user expectation. So
19:40 

19:40 we implement the feature or the function
19:42 

19:42 appropriately or not. Okay. Yep. Right.
19:47 

19:47 And the rest is about nonfunctional
19:48 

19:48 quality attributes. I already mentioned
19:50 

19:50 that about that. Okay. Yep. But first
19:54 

19:54 step right. Okay. This is the SQA
19:57 

19:57 planning. The first step we identify the
19:59 

19:59 quality attributes that we need to
20:01 

20:01 consider and then we need to define what
20:04 

20:04 are the activities, processes, standard
20:06 

20:06 that will be employed. Okay. So I
20:09 

20:09 already mentioned about the uh what is
20:11 

20:11 that the um uh quality attributes. The
20:14 

20:14 next step I'm going to talk about the
20:16 

20:16 SQA and the testing approaches. Okay.
20:18 

20:18 How can we test or assure the quality of
20:21 

20:21 the software system? Okay. Now the basic
20:25 

20:25 uh uh the classic uh approach is called
20:29 

20:29 software VMBB okay or the V model in
20:31 

20:31 software development which stand for
20:34 

20:34 okay verification and the validation all
20:36 

20:36 right
20:38 

20:38 verification and the validation
20:40 

20:40 verification is about are we building
20:43 

20:43 the product right okay and basically is
20:46 

20:46 is a process to determine if the
20:48 

20:48 software is designed and developed as
20:50 

20:50 per the specified requirement or not
20:52 

20:52 okay that's The verification you want to
20:54 

20:54 verify whether we develop everything
20:57 

20:57 that is aligned with the uh specified
20:59 

20:59 requirement or not. But on the other
21:02 

21:02 hand, okay, validation is about are we
21:05 

21:05 building the right product. Okay, it's
21:07 

21:07 about the it is the process of checking
21:09 

21:09 if the software has met the client true
21:11 

21:11 needs and the expectation. Okay. So
21:14 

21:14 validation you want to validate with the
21:16 

21:16 end user and some common activity is
21:20 

21:20 okay acceptant testing usability testing
21:22 

21:22 you want to validate okay whether it is
21:26 

21:26 uh whatever we implement is actually
21:29 

21:29 correct or not okay with the end user
21:31 

21:31 but verification is about you verify the
21:34 

21:34 code whether it meets the requirement or
21:37 

21:37 not okay
21:39 

21:39 all right so that's the v model but the
21:42 

21:42 next is the waterfall. Okay, I think
21:45 

21:45 everyone understand the waterfall uh
21:47 

21:47 software development process and you
21:49 

21:49 know in chart is that we have uh it is a
21:53 

21:53 se sequential uh step right start from
21:56 

21:56 analysis requirement specification
21:58 

21:58 design implementation testing and
22:00 

22:00 integration operations and maintenance
22:02 

22:02 right and SQA is actually part of the
22:06 

22:06 testing and integration okay and there
22:09 

22:09 are a few step that we need to do okay
22:12 

22:12 first requirement analysis You want to
22:14 

22:14 analyze the requirement, what to test,
22:16 

22:16 okay, and what are the quality
22:18 

22:18 attributes that we need to consider.
22:20 

22:20 Then you develop the test plan, where do
22:23 

22:23 you want to test and how to test it?
22:26 

22:26 Okay, once you know where to test, okay,
22:29 

22:29 then you develop the test cases. Okay,
22:31 

22:31 test plan is about develop the test
22:33 

22:33 scenarios. Okay, then you develop the
22:35 

22:35 test case.
22:37 

22:37 For some of the test cases, you need to
22:39 

22:39 set up the environment. Let's say you
22:41 

22:41 want to test an Android application.
22:43 

22:43 Okay, which Android operating system
22:46 

22:46 that you want to consider, which version
22:47 

22:47 and things like that. Then you execute
22:50 

22:50 the test and then you finish the test
22:52 

22:52 cycle. Okay, so that's the SQA which is
22:56 

22:56 part of the waterfall. Okay, that's why
22:58 

22:58 we call waterfall style SQA. But the
23:01 

23:01 problem is that this is just only one
23:03 

23:03 phase. All right, there could be you
23:05 

23:05 know some silo with poor communication
23:07 

23:07 and collaboration as as well. For
23:09 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 6 of 14

23:09 example, when they develop the
23:11 

23:11 requirement, they don't know how to test
23:12 

23:12 and then they will talk about the uh
23:14 

23:14 with the tester. Okay. Sometimes when
23:16 

23:16 requirement change the document is not
23:18 

23:18 updated then how to test it. Okay.
23:20 

23:20 Everything is outdated already. So
23:23 

23:23 sometimes uh tester don't understand the
23:25 

23:25 business domain and the requirement as
23:27 

23:27 well because tester are not involved at
23:29 

23:29 the beginning of the software
23:31 

23:31 development process.
23:33 

23:33 Sometimes uh for for this process right
23:35 

23:35 we just test at the end which is some
23:37 

23:37 which is quite too late you know uh
23:39 

23:39 tester don't involve early you know so
23:42 

23:42 test at the end it means that um we
23:45 

23:45 already finished the implementation
23:47 

23:47 everything is completed and then once we
23:50 

23:50 test the software system we just
23:51 

23:51 discover that oh everything is wrong
23:55 

23:55 then what happened can we go back to the
23:57 

23:57 implementation or not for the waterfall
23:59 

23:59 no right so that's why it it doesn't
24:02 

24:02 work in in real world. Okay.
24:06 

24:06 And you know another thing is that uh
24:10 

24:10 there's a study shows that you know
24:12 

24:12 majority of the software defects of box
24:14 

24:14 are introduced early but detect later.
24:17 

24:17 Okay. Uh they found that majorities of
24:20 

24:20 the bus are introduced during the
24:22 

24:22 requirement and the analysis and design.
24:24 

24:24 Okay. Most of the bus are introduced
24:26 

24:26 here but they will not know until you
24:30 

24:30 know they detect it during the acceptant
24:33 

24:33 testing or in the production. Okay. For
24:36 

24:36 example during the requirement we want
24:38 

24:38 to develop a calculator application. We
24:41 

24:41 never talk about the UI. We never talk
24:43 

24:43 about the UX. We only know that you know
24:45 

24:45 there must be a number 0 to 9 and some
24:48 

24:48 button. Okay. But later on when we do
24:52 

24:52 the accept time testing the arrangement
24:54 

24:54 of the uh button or the the numbers that
24:57 

24:57 kind of thing are not in the right order
24:59 

24:59 and then then it is so hard to use right
25:01 

25:01 okay so that's why most of the bars are
25:04 

25:04 introduced during the requirement when
25:05 

25:05 the requirements are not clear things
25:07 

25:07 like that but they are detect you know
25:10 

25:10 most of the time they are uh usually
25:13 

25:13 detect during the acceptant testing or
25:15 

25:15 during the production. Okay, so the key
25:18 

25:18 question here is that how can we shift
25:21 

25:21 the QA process to the early phase of the
25:23 

25:23 software development. All right, that's
25:25 

25:25 why uh nowadays people call shiplift
25:29 

25:29 testing. Okay, the goal of the shiplift
25:32 

25:32 testing is to find bugs as early as
25:35 

25:35 possible and by doing this developers
25:37 

25:37 can fix this bug before they cause uh
25:40 

25:40 major problems. Right? Think about the
25:42 

25:42 waterfall. This is the traditional
25:45 

25:45 approach. Okay, we plan, develop and
25:48 

25:48 test, deploy. We found bugs here. Okay,
25:52 

25:52 which is like the what we found is that
25:55 

25:55 the cost of the you know to fix the bugs
25:57 

25:57 is uh too expensive, right? That's why
26:00 

26:00 we want to ship left shift the testing
26:03 

26:03 process left to the early phase of the
26:06 

26:06 software development. Okay. So we should
26:08 

26:08 start uh testing uh write some unit test
26:11 

26:11 or that kind of thing since the planning
26:14 

26:14 or development. Okay. It should not be
26:17 

26:17 at the end at all. All right. That's the
26:20 

26:20 purpose of the ship shiplift testing.
26:22 

26:22 Okay.
26:25 

26:25 And you know um another one is about
26:29 

26:29 deop testing. What does it mean? Okay.
26:31 

26:31 Because right now uh we adopt the
26:34 

26:34 continuous uh uh testing, integration,
26:38 

26:38 deployment and things like that, right?
26:40 

26:40 To make sure that we can uh deliver the
26:43 

26:43 software continuously. Okay. So that's
26:46 

26:46 why uh we tend to adopt dep of testing
26:50 

26:50 as well and normally uh testing is a
26:53 

26:53 part of this. Okay. However, the problem
26:56 

26:56 with the dep of testing is that testing
26:58 

26:58 is still a separate phase in the
27:00 

27:00 continuous loop. It's still not as early
27:03 

27:03 as possible. All right, it's not at all.
27:06 

27:06 So that's why I think the next step
27:10 

27:10 we're going to talk about agi testing.
27:12 

27:12 Okay, AI testing I think this is
27:14 

27:14 something that uh every groups uh should
27:17 

27:17 follow. Okay, what does it mean? It is a
27:20 

27:20 collaborative testing practices. Okay,
27:22 

27:22 that occur continuously.
27:25 

27:25 Okay, and when we talk about
27:28 

27:28 collaborative testing practices uh and
27:31 

27:31 occur uh continuously, it means that
27:34 

27:34 testing is not the face at all. It's
27:37 

27:37 about how can you test, you know, apply
27:40 

27:40 the testing practices throughout the
27:42 

27:42 software uh development process. All
27:44 

27:44 right, you need to test everything from
27:47 

27:47 the requirement, from the backlog, from
27:50 

27:50 everything. Okay, you need to test
27:51 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 7 of 14

27:51 everything. That means uh this is a book
27:54 

27:54 written by Lisa Chrisin and the Janet
27:56 

27:56 Griley. Okay, so they uh put a comment
28:01 

28:01 uh very nice uh in the sense that you
28:03 

28:03 know the purpose of the AI testing is to
28:06 

28:06 support the idea of the whole team
28:08 

28:08 responsibility for quality.
28:11 

28:11 So quality is the whole team
28:13 

28:13 responsibility. is not the tester at all
28:17 

28:17 but the product owner should consider
28:19 

28:19 the quality aspect as part of the you
28:22 

28:22 know uh product as well since at the
28:25 

28:25 beginning of the AI process make sense
28:27 

28:27 okay testing is to support the idea of
28:30 

28:30 the whole team responsibility for
28:32 

28:32 quality all right and what does it mean
28:35 

28:35 okay they say that with AI it's not only
28:38 

28:38 the tester or the QA team who feel
28:40 

28:40 responsible for quality okay there's no
28:43 

28:43 longer about the department. In the past
28:46 

28:46 they have you know uh QA department, QA
28:49 

28:49 team, QA that kind of thing. No QA or
28:53 

28:53 the quality should be integrated as part
28:55 

28:55 of the team. Okay. Everyone software
28:58 

28:58 engine every software engineers have to
29:00 

29:00 know how to test.
29:04 

29:04 Okay. And
29:07 

29:07 the focus of the agi you know
29:09 

29:09 development is uh to produce high
29:11 

29:11 quality software in a time frame that
29:13 

29:13 maximize its value to the business right
29:15 

29:15 so this is the job of the whole team not
29:17 

29:17 just the tester or some uh QA uh
29:21 

29:21 engineers that kind of thing okay
29:25 

29:25 don't forget okay um when we talk about
29:29 

29:29 um AI in the past there's a a uh
29:33 

29:33 manifesto Right. Same to AI testing.
29:37 

29:37 These are the values that they really
29:39 

29:39 want to focus. I'm going to go through
29:40 

29:40 one by one.
29:43 

29:43 We should you know uh as part of the
29:45 

29:45 agile testing we value testing
29:47 

29:47 throughout over testing at the end. Does
29:50 

29:50 it make sense? Waterfall we test at the
29:53 

29:53 end which is not good. Okay. Later on it
29:55 

29:55 takes uh it's uh we need to spend so
29:58 

29:58 much cost okay to fix the bug that kind
29:59 

29:59 of
30:01 

30:01 agi testing. Okay. We want to prevent
30:03 

30:03 the bugs. Okay, over fighting the bugs.
30:06 

30:06 We need to prevent as much as possible.
30:09 

30:09 It's different from fighting. Okay,
30:11 

30:11 prevent means we should consider the
30:13 

30:13 quality aspect from the beginning and we
30:15 

30:15 try to prevent the bugs to happen at the
30:17 

30:17 end as much as possible. Okay,
30:21 

30:21 testing understanding over shaking
30:23 

30:23 functionality. Okay, so we should test
30:27 

30:27 uh test the test the understanding. What
30:30 

30:30 what does it mean here? testing
30:32 

30:32 understanding over shaking
30:34 

30:34 functionality.
30:36 

30:36 So we need to you know understand
30:40 

30:40 I think this is about you know test
30:42 

30:42 whether the engineers actually
30:44 

30:44 understand the requirement or not. Okay.
30:47 

30:47 If they know what it is what exactly is
30:50 

30:50 the requirement they may not need to
30:52 

30:52 focus on the functionality. Does it make
30:54 

30:54 sense? Okay.
30:56 

30:56 So this is about test the understanding
30:58 

30:58 of the software engineers whether they
31:00 

31:00 understand the requirement or not.
31:03 

31:03 Building the best system over breaking
31:05 

31:05 the system. Okay. We consider the design
31:08 

31:08 the design pattern software design and
31:10 

31:10 modeling from the beginning. We want to
31:12 

31:12 build the best system that is easily to
31:14 

31:14 maintain easily to extend rather than
31:17 

31:17 you know we develop something and apply
31:19 

31:19 some testing technique to break whether
31:21 

31:21 we find bucks or not. Okay.
31:24 

31:24 We should value the team responsibility
31:26 

31:26 for quality rather than tester
31:28 

31:28 responsibility. Okay. So is the whole
31:31 

31:31 team responsibility. All right. And for
31:35 

31:35 the AI testing uh methodologies. Okay.
31:38 

31:38 There are different framework that we
31:40 

31:40 can apply. For example, behavdriven
31:42 

31:42 development, acceptant testdriven
31:45 

31:45 development or exploratory testing.
31:47 

31:47 Okay. Behavdriven development. What does
31:50 

31:50 it mean? BDD. Okay. BDD it means that
31:53 

31:53 first we describe the behavior what what
31:56 

31:56 is the behavior of the software system
31:59 

31:59 think about the
32:01 

32:01 uh let's say once the username and the
32:04 

32:04 password is provide the system will
32:07 

32:07 proceed uh to the next page blah blah
32:10 

32:10 blah that's the behavior of the login
32:13 

32:13 page that kind of thing right so we
32:14 

32:14 write the step definition we run it BDD
32:18 

32:18 okay and then check whether it follows
32:21 

32:21 the behavior as we specify or not. Okay.
32:25 

32:25 Or we can talk I think BDD is quite
32:29 

32:29 similar to the acceptance uh driven
32:31 

32:31 development. Okay. We write the unit
32:33 

32:33 test. We we write the acceptant test. We
32:36 

32:36 write the unit test. We test whether it
32:38 

32:38 is pass or not. If not then we refactor
32:41 

32:41 it. Okay.


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 8 of 14

32:43 

32:43 Exploratory testing it means that it's
32:45 

32:45 more like random testing. Okay. We try
32:47 

32:47 to explore whether the feature works or
32:50 

32:50 not. Okay. We learn what is the
32:52 

32:52 functionality of the software system. We
32:54 

32:54 decide the test cases. We execute and we
32:57 

32:57 analyze whether the test is pass.
32:60 

32:60 Okay.
33:02 

33:02 All right. I think uh in the past okay I
33:05 

33:05 mentioned about dep of testing and what
33:08 

33:08 happened with the of depth of testing is
33:10 

33:10 that testing is the separate phase
33:12 

33:12 right. So the next question how can we
33:14 

33:14 integrate the testing throughout the
33:16 

33:16 depth of testing? Okay. So that's why
33:18 

33:18 they call holistic testing strategy for
33:21 

33:21 Agi team. So we want to combine you know
33:24 

33:24 Agi testing and the depop together. All
33:27 

33:27 right. Okay. So first of all okay
33:30 

33:30 testing done early in the early cycle.
33:32 

33:32 So we need to test the idea determine
33:35 

33:35 the value during the discovery phase.
33:37 

33:37 Okay. Then we create a share a share
33:40 

33:40 understanding. Okay. Do you remember
33:43 

33:43 testing the understanding? We test
33:45 

33:45 whether the stakeholder or the software
33:47 

33:47 engineers actually share the same
33:49 

33:49 understanding or not. Okay. Identify the
33:52 

33:52 risk, test the assumption, create the
33:54 

33:54 testable stories.
33:57 

33:57 Once you understand the requirement and
33:59 

33:59 everything, then you're going to you
34:01 

34:01 know come up with the behavior. What
34:03 

34:03 what do you think that the software
34:04 

34:04 should behave? Okay. So you can create a
34:07 

34:07 prototype whatsoever. So you once you
34:10 

34:10 test the purpose of this one is to test
34:12 

34:12 to prevent the defect right you know
34:15 

34:15 that what is the final outcome you test
34:17 

34:17 from the beginning yeah and then once
34:20 

34:20 you develop it and build it then you can
34:22 

34:22 test the rest okay you can do the
34:24 

34:24 automate test uh test stories test the
34:27 

34:27 feature whatsoever all right and then
34:29 

34:29 yeah so throughout the process hi
34:32 

34:32 testing and the dep of combined together
34:35 

34:35 is called holistic testing
34:39 

34:39 Okay, the principles of the AI testing
34:41 

34:41 is that we uh support the continuous
34:45 

34:45 testing. Okay, we're going to test
34:47 

34:47 continuously and that means we can get
34:51 

34:51 the continuous feedback from the
34:53 

34:53 stakeholder or the client as well. All
34:55 

34:55 right. And when we apply the AI testing,
34:60 

34:60 okay, it means that we should involve
35:02 

35:02 the whole team. It's not just one
35:04 

35:04 individual responsibility, but it's a
35:06 

35:06 whole team responsibility. Okay. You can
35:09 

35:09 easily uh uh quickly get the feedback as
35:12 

35:12 well. All right. Yeah. And things like
35:14 

35:14 that. Okay. You don't need to heavily
35:16 

35:16 focus on the documentation because we
35:18 

35:18 follow the AI uh software development
35:21 

35:21 process. Okay. Yeah. And we prioritize
35:24 

35:24 the customer satisfaction. Yeah. Okay.
35:28 

35:28 When we talk about the AI uh testing, we
35:30 

35:30 need to understand the AI testing
35:32 

35:32 quadrant. Okay, what does it mean? It's
35:34 

35:34 like you know they divide the testing
35:37 

35:37 process into four part. So that means
35:39 

35:39 that's quadrant. Okay. And among the
35:42 

35:42 four quadrants, the left two. Okay. The
35:45 

35:45 left two here. Uh yeah, the left two
35:48 

35:48 here. Okay. Uh tell whether the tester,
35:52 

35:52 okay, tell the tester which code to
35:54 

35:54 write and the right to quadrant. Okay.
35:56 

35:56 Uh help them understand the code better
35:59 

35:59 with the feedback from the uh uh client
36:02 

36:02 whatsoever. Okay. So let's take a look.
36:06 

36:06 Quadrant means that we're going to start
36:07 

36:07 from the quadrant one. Okay. You can you
36:10 

36:10 know write the unit test uh to support
36:13 

36:13 the team. This can be done automated or
36:15 

36:15 manual uh but you when you do the unit
36:18 

36:18 testing is not uh business facing yet.
36:21 

36:21 You didn't interact with the customer.
36:24 

36:24 Okay. But you test whether the uh
36:26 

36:26 functionality of the software system is
36:28 

36:28 actually correct or not.
36:31 

36:31 Once uh it is correct then you you know
36:34 

36:34 run the story test prototype testing
36:37 

36:37 that kind of thing with the business
36:39 

36:39 facing okay with the customer that kind
36:41 

36:41 of thing and then you can do some user
36:44 

36:44 accept time testing as well usability
36:46 

36:46 testing but this part has to be manual
36:49 

36:49 right once we get get the feedback from
36:51 

36:51 the client or customer then we can you
36:55 

36:55 know uh test the rest like performance
36:57 

36:57 testing load testing security testing so
36:60 

36:60 this is quadrant, okay, of the uh AI
37:03 

37:03 testing.
37:05 

37:05 All right.
37:20 

37:20 Any
37:22 

37:22 any questions so far?
37:25 

37:25 Probably all good. So that's a different
37:27 

37:27 types of the you know SQA process. Okay,
37:30 

37:30 for different SQA process we talk about
37:34 

37:34 the set of activities how to test the
37:36 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 9 of 14

37:36 software system but how to test it we're
37:38 

37:38 going to start talking about that from
37:40 

37:40 now okay software testing
37:43 

37:43 all right
37:46 

37:46 why do we need to test a software system
37:48 

37:48 right so if you look at uh this figure
37:51 

37:51 okay let's start uh from you know
37:56 

37:56 uh
37:58 

37:58 yeah from the top Yeah, I have seen you
38:00 

38:00 have fixed the bug. What have you done?
38:03 

38:03 Okay. What did you do? Okay. And then,
38:05 

38:05 oh yeah, yeah, yeah, yeah, yeah, yeah. I
38:07 

38:07 just swapped the two lines. Okay. Uh,
38:09 

38:09 and then the probably your your
38:12 

38:12 colleague ask you and why? Why you ask?
38:15 

38:15 Uh, no, sorry. Why you do that? Why you
38:17 

38:17 swap the two lines? And then the
38:19 

38:19 engineers cannot really answer, right?
38:21 

38:21 Okay, don't ask me. So, here the thing
38:24 

38:24 is that if you don't know how your code
38:26 

38:26 work, it doesn't work at all. Okay, you
38:29 

38:29 just don't know it. You don't know what
38:31 

38:31 what what what what is your code at all.
38:34 

38:34 Okay,
38:37 

38:37 so you know and when you develop the
38:39 

38:39 software system they found that 50% of
38:42 

38:42 the software development the cost. Okay,
38:44 

38:44 you actually spend time to test the
38:46 

38:46 software system whether it is correct or
38:48 

38:48 not. Okay. All right. So
38:52 

38:52 that means right now with the with the
38:55 

38:55 ship and the generative AI, I think the
39:00 

39:00 the generative AI can generate any code,
39:03 

39:03 right? But the key question is that
39:05 

39:05 whether you actually understand the code
39:07 

39:07 or not. Okay. So you have to test your
39:10 

39:10 own software system, test your own code.
39:12 

39:12 Okay.
39:14 

39:14 So that means uh software testing,
39:16 

39:16 right? is the process of evaluating and
39:18 

39:18 verifying the software products uh to
39:21 

39:21 you know make sure whether it is uh
39:23 

39:23 perform as uh supposed to do or not.
39:25 

39:25 Okay. And the benefits of the software
39:28 

39:28 testing is to prevent the bugs, detect
39:30 

39:30 the bugs, reduce the software
39:31 

39:31 development cost, improve the
39:33 

39:33 performance that kind of thing. There
39:36 

39:36 are different types of the software
39:37 

39:37 testing like you want to test the
39:39 

39:39 usability stress testing, non-functional
39:42 

39:42 testing, security testing, requirement
39:44 

39:44 testing whatsoever. All right, there are
39:46 

39:46 different aspects of the software
39:48 

39:48 testing and there are different methods
39:50 

39:50 as well. Okay, so if you look at the
39:53 

39:53 figure on the right here, okay, we start
39:56 

39:56 from the software testing. Okay, you can
39:59 

39:59 look uh or you can apply like two
40:01 

40:01 approaches to test the software system.
40:04 

40:04 First is dynamic. Second is a static.
40:07 

40:07 What does it mean? Dynamic means you
40:10 

40:10 actually execute the code. Static means
40:12 

40:12 you just only look the code without
40:14 

40:14 executing any code. Okay, static means
40:17 

40:17 that uh an example could be okay review
40:20 

40:20 during the walkthrough meeting code
40:23 

40:23 review. Think about that. That's a
40:25 

40:25 static okay you look at the code okay
40:27 

40:27 and see whether there is any bug you
40:29 

40:29 understand the code or not is there any
40:32 

40:32 comment you know.
40:35 

40:35 All right, dynamic uh you know it means
40:38 

40:38 that you actually execute the code,
40:41 

40:41 execute the test cases to test the code.
40:43 

40:43 So there are different approaches white
40:45 

40:45 box and the black box here. Okay, black
40:48 

40:48 box mean that you develop the test
40:50 

40:50 cases, you test the code without knowing
40:53 

40:53 what is actually inside. White box means
40:57 

40:57 that you actually know what is inside
40:59 

40:59 and then you try to cover everything as
41:02 

41:02 much as possible. Okay. So, black box
41:05 

41:05 you generate the test cases based on the
41:06 

41:06 requirement. White box you generate the
41:08 

41:08 test cases based on the code. All right.
41:11 

41:11 Okay. And yeah. So, we're going to go
41:14 

41:14 into detail black box and the white box.
41:25 

41:25 There are four levels of the software
41:28 

41:28 testing. Okay. The first level which is
41:30 

41:30 the lowest level is called unit testing.
41:33 

41:33 It means that we want to test the unit
41:36 

41:36 function. Okay. Like for example uh you
41:40 

41:40 create a python function. Okay. Define
41:43 

41:43 the function add input a and b. Okay.
41:47 

41:47 Then when you want to test this method
41:49 

41:49 okay that's the unit testing level. All
41:51 

41:51 right. But let's say think about the
41:53 

41:53 calculator application. If you want to
41:56 

41:56 do the integration testing, it means
41:58 

41:58 that you test multiple operation
41:60 

41:60 together like addition uh what is that
42:03 

42:03 uh minus multiplication division and
42:06 

42:06 things like that. Okay, you integrate
42:08 

42:08 multiple functions or system testing you
42:11 

42:11 focus on the non-functional requirement
42:14 

42:14 the performance and things like that.
42:16 

42:16 Accept time testing you test with the
42:18 


## Week 7 | Transcripts

**Source:** `Week7\Week 7 - Software Quality and Testing.txt`

**Unit:** Transcript chunk 10 of 14

42:18 customer. Okay, that's a four levels of
42:20 

42:20 the software testing
42:24 

42:24 and the goal of the software testing is
42:26 

42:26 to eliminate fall, error and the
42:29 

42:29 failure. Okay, these three terms looks
42:33 

42:33 uh similar but they are not the same.
42:35 

42:35 All right. Okay, let's go through one by
42:38 

42:38 one what does it mean? Okay, so these
42:41 

42:41 term are often used interchangeably but
42:43 

42:43 they are not the same. Four or four.
42:46 

42:46 Okay. Uh describe the mistake in any
42:49 

42:49 phase of the software development
42:50 

42:50 process. These are the four things like
42:53 

42:53 that. But when you execute and there is
42:56 

42:56 something wrong. Okay. During the
42:58 

42:58 runtime, right? This is called bug or
43:01 

43:01 there is an error. Okay. But some error
43:04 

43:04 may not result in a failure. All right.
43:07 

43:07 Failure means uh something that is uh
43:09 

43:09 external to the program. Okay.
43:13 

43:13 Which makes it uh not meeting the
43:15 

43:15 criteria. All right. So basically uh you
43:18 

43:18 uh start from the fall could be
43:20 

43:20 something as part of the software
43:21 

43:21 development process. Okay. And then
43:24 

43:24 error you execute the code there is a
43:27 

43:27 bug that kind of thing. So that's happen
43:29 

43:29 during the runtime or failure. All
43:32 

43:32 right.
43:33 

43:33 So let's take a look here. Let's say you
43:36 

43:36 have a Google form. You have a data
43:39 

43:39 validation in the form submission which
43:41 

43:41 which ask about age of the user. Okay.
43:44 

43:44 The error of uh here could be that the
43:47 

43:47 form accept negative value for the age
43:50 

43:50 right so which is uh no it should not
43:52 

43:52 happen right that's the error but the
43:55 

43:55 failure could be that you know the form
43:57 

43:57 submission crash this is external to the
43:60 

43:60 code okay the submission crash when the
44:02 

44:02 user input neg uh input the negative
44:05 

44:05 values for the age right okay example
44:09 

44:09 two right uh this is about the payment
44:11 

44:11 processing feature in an e-commerce
44:13 

44:13 application
44:14 

44:14 So let's say when you click the place
44:16 

44:16 order button what will happen the error
44:19 

44:19 here could be that you know the system
44:21 

44:21 calculate the total amount uh deal
44:23 

44:23 incorrectly this is the error not the
44:25 

44:25 failure but the failure of uh you know
44:29 

44:29 this uh scenario okay here could be that
44:32 

44:32 you know the system encounter or uh
44:35 

44:35 internal server error and fail to
44:37 

44:37 complete the payment transaction that's
44:39 

44:39 a failure okay when something happened
44:42 

44:42 outside of the programs that's a failure
44:44 

44:44 When you know when the move uh shopping
44:50 

44:50 system is out of order, that's a
44:52 

44:52 failure. Okay. But when the move uh
44:55 

44:55 shopping cart calculate incorrect uh
44:58 

44:58 payment amount, that's an error in the
45:00 

45:00 system. Okay.
45:03 

45:03 All right. Dista. Okay. This is a a
45:07 

45:07 scientist uh you know they say that
45:09 

45:09 testing only can prove the presence of
45:11 

45:11 the box but not their absence. It means
45:13 

45:13 that you have the software system. Okay,
45:16 

45:16 you have the software system. You test
45:18 

45:18 it. So you only know whether the test
45:21 

45:21 case is actually pass or fail, right?
45:24 

45:24 But when you test everything and all of
45:27 

45:27 the test case is pass, okay, it doesn't
45:30 

45:30 mean that there's no bug at all. Okay?
45:33 

45:33 So testing can only prove the presence
45:36 

45:36 of the bug but not their absence at all.
45:38 

45:38 Okay? That's the uh limitations of the
45:41 

45:41 software testing.
45:43 

45:43 And in real world scenarios
45:46 

45:46 testing is actually hard and complex
45:48 

45:48 right because you know right now we
45:51 

45:51 develop or deploy software as a API
45:54 

45:54 right there are lots of uh complex
45:58 

45:58 software architecture there presentation
45:60 

45:60 tier business tier data access tier
46:02 

46:02 whatsoever to access the database there
46:05 

46:05 are so many components that we need to
46:07 

46:07 test and it is so complex it's so
46:17 

46:17 So because a software is complex right
46:20 

46:20 and requirement are subject to change
46:22 

46:22 all the time. Uh small change can have a
46:24 

46:24 huge repercussion right and things like
46:27 

46:27 that. So then how can we test it uh
46:30 

46:30 effectively. Okay.
46:32 

46:32 So that's a question how to test and
46:34 

46:34 what to test. Um let's say this is the
46:37 

46:37 uh uh if you follow the waterfall uh you
46:41 

46:41 know
46:43 

46:43 waterfall software development process
46:45 

46:45 first you come up with the plan right
46:47 

46:47 software development plan SDP and then
46:50 

46:50 you come up with the high level uh
46:52 

46:52 requirement and the design document okay
46:54 

46:54 this is what you are doing in the uh
46:57 

46:57 what is that assessment one and the
46:59 

46:59 assessment two okay and then the next
47:01 

47:01 step is that once you implement the
47:03 

47:03 software system you need to come up with
47:04 

47:04 the test plan as well. How to test and
47:07 

47:07 what to test. That's the key point here.
47:09
