# FIT5136 Lecture Notes / Slides Extract - Part 03 of 05

- Category: `lecture_notes_slides`
- Week range: Week 5 to Week 8
- Token count (`o200k_base`): 25318
- Scope: Week1-Week11 local course files; `Assignment` excluded
- Output file: `FIT5136_lecture_notes_slides_part_03_W05-W08.md`
- Extraction note: body text is copied/extracted from the listed local files; Markdown headings were added only for source, page, and chunk navigation.

## Sources Covered In This Part

- `Week5\UseCaseRequirements.pdf`
- `Week5\UML Class Relationship Diagrams.pdf`
- `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`
- `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`
- `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`
- `Week8\Module coupling and cohesion.pptx.pdf`

---

## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UseCaseRequirements.pdf`

**Unit:** Page 23 of 23

Use Case-based Requirements 
© Laurie Williams 2004                                                                                                               23 
8. “ Select an Item” is a use case for the vending machine’s software. Describe the flow 
of event of this use case. 
9. Suppose you are given a task to design the use cases for software run in a vending 
machine which sells soft drink. Identify a misuse case for the vending machine’s 
software. Also, give a textural description for the misuse case. 
10. So far, we have learned two methods to specify requirements. Discuss when the use 
case method is preferred, and when it is not. 
11. Suppose we are writing a simple browser. This browser can read a “static” HTML file, 
and show the content on the screen. A static HTML file is a plain HTML file that 
contains neither dynamic scripts such as JavaScript, nor server side scripts such as 
JSP. This browser only displays the content. It does not have forward or backward 
buttons. Consider only the functional requirements. 
A. Develop a use case SRS document. 
B. Develop a formal SRS document. 
C. Comparing these two artifacts. Which one do you think is better for this project? 
Why? 
12. Use your knowledge about ATM. Describe the possible misuse cases for the ATM. 
Also, develop a formal SRS document that focuses on security and privacy concerns. 
Do the misuse cases help to identify these security and privacy requirements? In your 
opinion, which is the better way to describe the security and privacy requirements? 
Justify your answers. 
 


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 1 of 16

 
  
UML Class Relationship Diagrams
Steven Zeil
Last modiﬁed: Sep 20, 2018
Contents:
1 Class Relationship Diagrams
2 A Class, in Isolation
2.1 Attributes
2.2 Operations
3 Generalization Relationships
4 Associations
4.1 Naming Your Relationships
4.2 Multiplicity
4.3 Navigability
5 Specialized Associations
5.1 Aggregation
5.2 Composition
5.3 Qualiﬁcation
5.4 Dependency
6 Other Class Diagram Elements
7 Drawing UML Class Diagrams
8 The Documentation Narrative
Next we turn to more formal documentation that you can expect to show outside your team and probably to
retain for the lifetime of the project.
We will employ UML notation for this.
UML notation has quickly become an industry standard
with applications outside of “traditional” software engineering: e.g., DBs
UML Diagrams
UML provides a number of different diagrams
use case diagrams
class relationship diagrams
interaction diagrams
sequence diagrams
collaboration diagrams
package diagrams
state diagrams
activity diagrams
deployment diagrams
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 1/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 2 of 16

We’ll look eventually at the ones shown in italics, starting with class relationship diagrams.
Diagramming in Context
The diagrams are part of an overall documentation strategy.
The purpose of that strategy is communication.
We don’t usually draw diagrams to stand by themselves.
Instead, like the diagrams that appear in, say, your textbook, each one is intended as part of a
larger document, much of which will be explanatory text.
Furthermore, we draw diagrams for the same reasons we write sentences and paragraphs, to
communicate some speciﬁc idea.
If a diagram is too complicated to be understood, it’s no more use than a sentence that is
too complicated to be understood.
If a diagram is too vague to convey any deﬁnite meaning, it has no more value than an
equally vague sentence.
The success or failure of a diagram lies entirely in its ability to communicate what the author intended.
The diagrams are actually the representation of a formal “language” and are expected to make
statements that are meaningful according to the rules of that language.
1 Class Relationship Diagrams
A class relationship diagram describes the types of objects in the system and selected static relationships
among them.
The relationships can be
generalization (e.g., a Librarian is a specialized kind of Library Staff)
association (e.g., a Patron may have up to 20 Publications checked out at one time)
Perspectives
A diagram can be interpreted from various perspectives:
Conceptual: represents the concepts in the domain
perhaps only loosely related to the software classes that will implement them
Speciﬁcation: focus is on the interfaces of ADTs in the software.
Implementation: describes how classes will implement their interfaces
The perspective affects the amount of detail to be supplied and the kinds of relationships worth presenting.
The choice of perspective depends on how far along you are in the development process. During the
formulation of a domain model, for example, you would seldom move past the conceptual perspective.
Analysis models will typically feature a mix of conceptual and speciﬁcation perspectives. Design model
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 2/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 3 of 16

development will typically start with heavy emphasis on the speciﬁcation perspective, and evolve into the
implementation perspective.
The choice of perspective also depends on the context of the document in which it appears. We don’t create
diagrams just for the sake of creating diagrams. We create them to communicate with someone. Diagrams are
a part of an overall documentation process. If you think about the diagrams that appear, for example, in one
of your textbooks, you don’t see page after page of diagrams without supporting text. Instead, the diagrams
are presented along with explanatory text, as a way of clarifying and emphasizing points being made in the
overall narrative ﬂow of the document. Good diagrams can reduce the amount of wordy and often technically
stilted text that would otherwise be required.
The same is true when documenting a model. If you are trying to explain a concept in your model, an
accompanying diagram should be at the conceptual level. If you are trying to explain the details of how
objects interact, the speciﬁcation perspective may be more appropriate. if you are trying to explain an
unexpected feature of how you have implemented or plan to implement a feature, you are probably going to
portray things from an implementation perspective. Even late in the development of the design model, you
may ﬁnd it necessary to switch back and forth from one perspective to another in order to be an effective
communicator.
2 A Class, in Isolation
A class can be diagrammed as
 
We’ve already seen the three-part form of this.
But in the course of writing a full set of documentation, a class might appear multiple times in different
diagrams. It could be distracting to list out all of tha attributes and operations every time it appears.
Instead, you can use the simpler name-only form when discussing a class whose attribute and operation
details are given elsewhere, particularly if the attributes and operations of the class were not relevant to the
idea you wanted that diagram to communicate.
Even an Empty Section has Meaning
Note that these are not equivalent:
 
The left diagram says that we aren’t discussing the attributes and operations.
The right diagram says that this class has no attributes and operations.
Some authors might show some attributes and operations in one diagram and others in another,
in order to focus attention on the ones relevant to the current discussion.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 3/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 4 of 16

In that case, we would say that the right diagram means that there are no relevant attributes and
operations.
2.1 Attributes
Attributes are given as
visibility name: type = defaultValue
Only the name or type is required. The others may be added when relevant:
visibility: + (public), # (protected), or - (private)
Only for implementation perspective.
When you are only talking about concepts or interface speciﬁcations, the idea of a “private”
anything is irrelevant.
 
Attributes are usually single values.
Ones that take multiple values (lists, etc.) are generally represented using associations.
2.2 Operations
Operations are given as
visibility name (parameterlist) : return-type
Again, the amount of detail depends on the perspective (and on how much has actually been decided)
 
3 Generalization Relationships
A class (the “subtype”) is considered to be a specialized form of another class (the “supertype”) or,
alternatively, the supertype is a generalization of the subtype if
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 4/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 5 of 16

conceptual: all instances of the subtype are also instances of the supertype
speciﬁcation: the interface of the subtype contains all elements of the interface of the supertype
The subtype’s interface is said to conform to the interface of the supertype
implementation: the subtype inherits all attributes and operations of the supertype
Diagramming Generalization
The UML symbol for this relationship is an arrow with an unﬁlled, triangular head.
 
Read this arrow as “is a specialization of”, “is a kind
of”, or “is a”. (The latter can be a bit ambiguous
however, as we might also say that Webster’s
Dictionary “is a” Book, but that’s not a generalization
relationship.
We infer from the relationship that books and
magazines have titles and dates of publication and that
we can get their content. However, not all publications
have ISBNs.
Multiple Specializations
 
Some classes may participate in multiple generalization relationships. The arrows are grouped together to
indicate related, mutually exclusive, divisions:
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 5/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 6 of 16

4 Associations
An association is any kind of relationship between instances of classes.
Generalization is not an association because it is a relation between the classes themselves, not
between their instances (objects).
In a conceptual perspective, associations represent general relationships. In a speciﬁcation perspective,
associations often denote responsibilities.
Diagramming Associations
 
Associations are shown as lines connecting classes.
Plain associations like these are not particularly
useful.
This one tells us, for example, that some
spreadsheets have some kind of relationship
with some cells.
Only in very rare circumstances would that be a useful insight into the author’s understanding of
the spreadsheet world.
Decorations
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 6/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 7 of 16

 
We make the associations meaningful by attaching
various decorations.
4.1 Naming Your Relationships
Relationship Names
Most important of these are the decorations that name the relationship being shown.
 
Names: Names of relationships are written in
the middle of the association line.
Good relation names make sense when you read
them out loud:
“Every spreadsheet contains some
number of cells”,
“an expression evaluates to a value”
They often have a small arrowhead to show the direction in which direction to read the relationship,
e.g., expressions evaluate to values, but values do not evaluate to expressions.
Roles
 
Roles: a role is a directional purpose of an
association.
Roles are written at the ends of an association
line and describe the purpose played by the
associated class in the relationship.
E.g., A cell is related to an expression. The nature of the relationship is that the expression is the
formula of the cell.
Roles and Attributes
 
In a speciﬁcation or implementation perspective, roles often correspond to attribute names. These two
representations are, in a sense, equivalent.
If we have conventions for naming attribute retrieval functions (e.g., get/set) , we can infer those from
the role name.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 7/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 8 of 16

Roles versus Attributes
When should you use attributes within a class and when should you use associations with role names?
Lean towards using associations when the relationship is not one-to-one.
Use associations when you want to target the attribute’s class for other associations (e.g., the “evaluates
to” association in the earlier diagram.
Unnamed Associations are Useless
As a rule, I would argue that every association should have either a name or roles
However, generic names like “has”, “contains”, or “is a” should be avoided by using one of the
specialized associations described later.
Unnamed Associations are Useless (cont.)
Not everyone agrees.
Some authors suggest that, if neither is given explicitly, then the association should be considered to
have roles named for the classes.
In other words, this
 
would default to
 
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 8/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 9 of 16

Neither of these is an attractive choice, but, in practice, there are generally better options.
4.2 Multiplicity
Multiplicity indicates how many instances of a class participate in the relationship.
Multiplicity is encoded as:
k: Exactly k instances (where k is an integer or a known constant)
k..m: Some value in the range from k to m (inclusive)
*: Denotes the range 0..inﬁnity. Can also be used on the upper end of a “..”, e.g., 1..* means “at least
one”.
Diagramming Multiplicity
 
This diagram above indicates that
each spreadsheet contains any number of cells,
but that
a cell is contained within exactly one
spreadsheet.
Each cell contains exactly one expression and one value, and these values and expressions are not
shared with other cells.
4.3 Navigability
 
Navigability arrows indicate whether, given one
instance participating in a relationship, it is possible to
determine the instances of the other class that are
related to it.
The diagram above suggests that,
given a spreadsheet, we can locate all of the
cells that it contains, but that
we cannot determine from a cell in what spreadsheet it is contained.
Given a cell, we can obtain the related expression and value, but
given a value (or expression) we cannot ﬁnd the cell of which those are attributes.
Navigability and Role Names
There’s a relationship between navigability and role names.
 
In perspectives and relationships where the role names are attribute names, we would not have a role name
for an un-navigable direction of an association.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 9/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 10 of 16

Hence, we have no role name naming the cell related
to a value or expression.
Navigability and Perspectives
Navigability is probably not useful in most conceptual diagrams.
In a speciﬁcation/implementation diagram, if no arrows are shown on an association, navigability
defaults to two-way.
For example, in a speciﬁcation perspective, this
 
defaults to
 
In an implementation perspective, this would imply pointers in each object going to the related
objects.
5 Specialized Associations
Certain kinds of associations occur so frequently that they are given special symbols that replace names and
(often) role labels.
5.1 Aggregation
Denoted by an arrowhead drawn as an unﬁlled diamond, aggregation can be read as “is part of” or, in the
opposite direction as “has a”.
 
This diagram suggests that cells are part of a spreadsheet and that an expression and a value are each part of a
cell.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 10/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 11 of 16

Aggregation Details
The multiplicity at the arrowhead defaults to “1”.
Aggregation is almost never named and roles are only used if the attribute name would be unexpected.
There is a lot of variation in deciding when to use use aggregation.
For example, experts might disagree on whether a Library can be represented as an aggregate of
its Librarians and of its Patrons.
I recommend reading your suggested aggregations, out loud, as “is part of” and asking yourself
whether they make sense.
Example: Should This Be Aggregation?
 
For example, this diagram tries to circumvent our rule that attributes are single-
valued by having a “single” set as an attribute.
That would be OK in an implementation perspective (i.e., in a design
model),
but not in an earlier model/perspective where it prematurely suggests a data
structure.
Though if a more neutral “seq. of” or “coll. of” were used, it might
be OK.
Example: Should This Be Aggregation? (2)
 
This alternative would also be OK in a design model.
But it’s terrible in a conceptual perspective and uncomfortable in a
speciﬁcation perspective.
If I read this as “books can be part of a patron”, I get a mental
picture of books being surgically implanted into people. I would
not accept that in a domain or analysis model.
Example: Should This Be Aggregation? (3)
 
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 11/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 12 of 16

This one is no better in the earlier perspectives.
If “a patron can be part of a book”, does that mean that I will ﬁnd ﬂat
little people pressed between the pages?
I’m starting to feel like I will never visit a library again.
Example: Should This Be Aggregation? (4)
 
So, for conceptual or speciﬁcation perspectives, I’d avoid aggregation in this case
and fall back to a general association.
(This also captures the bi-directional navigability with a bit more elegance
as well.)
5.2 Composition
Composition is stronger form of aggregation. It implies that the “lifetime” of the parts is bound to the lifetime
of the whole.
The usual test to see if composition applies is to ask, “if I delete/destroy the container, do the parts go
away as well?”
Composition is denoted by an arrowhead drawn as a ﬁlled-in diamond.
Composition Example
 
This diagram suggests that destroying a cell would
also destroy its value and formula. That makes sense if
the cell does not share those components with other
objects.
However, destroying a spreadsheet does not
necessarily destroy its cells.
(We can infer that because, if the cells have been cut or copied to the clipboard, the spreadsheet could
be destroyed and yet the cells would remain available for pasting into some other spreadsheet.)
5.3 Qualiﬁcation
A qualiﬁed association describes a situation in which one class is related to multiple instances of another, but
the collection of related instances is “indexed” by a third class.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 12/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 13 of 16

 
This diagram indicates that a spreadsheet
provides access to cells retrieved by cell name.
It suggests an eventual implementation by
something along the lines of a map or table.
5.4 Dependency
A class A depends on another class B if a change to the interface of B might require alteration of A.
A dependency is indicated by a dashed line ending at a navigability arrow head.
Dependencies have little use outside of an implementation perspective.
Dependency Example
 
This diagram shows a system that has been
decomposed into three major subsystems.
The Model is the core data – the stuff that this
program is really all about.
The View is the portion of the code responsible
for printing or drawing portrayals of the model
data - for example, code to render graphics on a
screen as part of a GUI.
The Controller is the portion of the code
responsible for accepting interactive inputs
(mouse clicks, key presses, etc) and responding
to them.
MVC
 
The dependencies shown here are the deﬁning
characteristic of the MVC approach to user interface
design:
the controller depends upon, and therefore can make
calls upon, the model
(e.g., if someone enters a new data value via a GUI)
and upon the view (e.g., someone clicks on a scroll bar
or zoom button to alter the view without actually
affecting the data).
MVC
 
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 13/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 14 of 16

The dependencies shown here are the deﬁning
characteristic of the MVC approach to user interface
design:
the controller depends upon, and therefore can make
calls upon, the model
Neither the view nor the model depend on the
controller.
The view depends on the model
you can’t draw something without being able to look
at it.
But the model does not depend on the view.
Why MVC?
 
The advantage of this interface design is that we can
radically change the user interface without altering the
core computations (the model).
6 Other Class Diagram Elements
We won’t use these as often, but you should be able to recognize them.
Parameterized Classes
 
Used to represent templates and similar concepts.
Constraints
 
Constraints can be added almost any place by writing them within brackets.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 14/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 15 of 16

Stereotypes
Stereotypes are an extension mechanism built in to UML. Written within <<…>>, these are labels used to
indicate that you are deviating slightly from the standard interpretation of a UML construct.
 
For example, an interface is a collection of related operations.
It is not a full-ﬂedged class.
We represent it, however, as a variation on the normal idea of a class.
Satisﬁes / Realizes
 
Another specialized association, this is actually a
combination of dependency with the arrowhead of
generalization.
7 Drawing UML Class Diagrams
In theory, you can use almost any drawing tool.
But general-purpose tools offer you more opportunities to mess up
Better to use a tool that “understands” UML
On our systems, we have
dia, an open-source product (Windows & Linux)
recommended
Visio, a commercial product from Microsoft (Windows)
Impossible to do some standard UML things
omit visibility markers
Frustrating to do others:
getting a simple 1-box class,
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 15/16


## Week 5 | Lecture Notes / Slides

**Source:** `Week5\UML Class Relationship Diagrams.pdf`

**Unit:** Page 16 of 16

using user-deﬁned types for attributes & function parameters
Data Entry Rather than Direct Formatting
Both tools work by allowing you to create a class box, then editing its properties
These properties include attributes and operations
Exporting the Final Product
As a general rule, you edit and save your documents in the tool’s native ﬁle format
Then export as graphics to be pasted into your documentation
Use vector graphics formats whenever possible
e.g., Use: PDF, EPS, SVG, WMF, EMF
Best choice depends on what your document tool can import
Avoid: GIF, BMP, , PNG
Especially avoid “lossy” raster formats: JPEG
8 The Documentation Narrative
Remember, we don’t draw diagrams just for the sake of drawing diagrams. Diagrams should contribute to an
overall narrative describing our model. (An example will be shown in the next set of notes.)
As we construct this narrative, we should merge the attribute and operation information from our isolated
class diagrams into the diagrams so that no information is lost.
Every class should be shown with its full set of known attributes and operations at least once.
Generally, we would show the full class details once only, unless the attributes and operations
are particularly relevant to understanding the narrative for multiple diagrams.
Technically, an isolated class diagram is a class relationship diagram. But such an un-informative
choice is, at best, a missed opportunity.
Try to ﬁnd a meaningful way to relate it to other classes in the model.
Each diagram should tell a reasonably cohesive story and should contribute to the surrounding text.
Beware of massive diagrams that try to pack too much into a single picture. That’s every bit as
bad as trying to cram all the ideas of a paper into a single paragraph.
 
  
© 2015-2018, Old Dominion Univ.
30/03/2026, 16:42 UML Class Relationship Diagrams
https://www.cs.odu.edu/~zeil/cs330/f18/Public/classDiagrams/classDiagrams__scroll.html 16/16


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 1 of 45

Week 6: Software Design 
and Modelling Part 2
1
- Sequence diagram
- Software Architecture
- Architecture patterns
- Detailed class diagram 
- Design issue
Mux Wang (He/Him)


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 2 of 45

MONASH UNIVERSITY recognises that its Australian 
campuses are located on the unceded lands of the 
people of the Kulin nations, and pays its respects 
to their Elders, past and present.


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 3 of 45

SDLC
3


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 4 of 45

Book Reference
4
https://monash.primo.exlibrisgroup.com/discovery/fulldisplay?docid=cdi_askewsholts_vlebooks_
9781305465268&context=PC&vid=61MONASH_AU:MONUI&lang=en&search_scope=MonashAl
l&adaptor=Primo%20Central&tab=MonashLibrary&query=any,contains,Satzinger%20%20Jackso
n%20and%20Burd%20(2005).%20%22Object-Oriented%20Analysis%20and%20Design%20with
%20the%20Unified%20Process%22.%20%27
Systems Analysis and Design in a Changing World Hardcover – 
International Edition, 29 January 2015
by John Satzinger (Author), Robert B. Jackson (Author), Stephen D. Burd (Author)
Other reference:
Week 5 additional reading 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 5 of 45

Sequence Diagrams


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 6 of 45

Sequence Diagrams
● A sequence diagram is a type of interaction diagram because it describes how—and in what order—a 
group of objects works together. 
● These diagrams are used by software developers and business professionals to understand requirements 
for a new system or to document an existing process. 
● Sequence diagrams are sometimes known as event diagrams or event scenarios.
● Benefits
○ Represent the details of a UML use case.
○ Model the logic of a sophisticated procedure, function, or operation.
○ See how objects and components interact with each other to complete a process.
○ Plan and understand the detailed functionality of an existing or future scenario.
○ Use them as a code implementation design in next stage!


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 7 of 45

Sequence Diagrams: Symbol and Notation
● Basic symbols and components
Symbol Name Description
 Object symbol Represents a class or object in UML. The object 
symbol demonstrates how an object will behave in the 
context of the system. Class attributes should not be 
listed in this shape.
Activation box Represents the time needed for object to complete a 
task. The longer the task will take, the longer the 
activation box becomes
Actor symbol Shows entities that interact with orare external to the 
system 
class:Class


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 8 of 45

Sequence Diagrams: Symbol and Notation
● Basic symbols and components
Symbol Name Description
 Package symbol Used in UML 2.0 notation to contain interactive 
elements of the diagram. Also known as as frame, this 
rectangular shape has a small inner rectangle for 
labeling the diagram.
Lifeline symbol Represents the passage of time as it extends 
downward. This dashed vertical line shows the 
sequential events that occur to an object during the 
charted process. Lifelines may begin with a labeled 
rectangle shape or an actor symbol.
Option loop symbol Used to model if/then scenarios, i.e., a circumstance 
that will only occur under certain conditions.


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 9 of 45

Sequence Diagrams: Symbol and Notation
● Basic symbols and components
Symbol Name Description
 Alternative symbol Symbolizes a choice (that is usually mutually 
exclusive) between two or more message sequences. 
To represent alternatives, use the labeled rectangle 
shape with a dashed line inside.
 Synchronous message symbol Represented by a solid line with a solid arrowhead. 
This symbol is used when a sender must wait for a 
response to a message before it continues. The 
diagram should show both the call and the reply.
 Asynchronous message symbol Represented by a solid line with a lined arrowhead. 
Asynchronous messages don’t require a response 
before the sender continues. Only the call should be 
included in the diagram.
 Reply message symbol Represented by a dashed line with a lined arrowhead, 
these messages are replies to calls.


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 10 of 45

Example: Create a Customer Account Use case
The following is provided as 
an example of how a 
sequence diagram might look.
 
This example is for 
illustration only and may not 
directly match the 
requirements or guidance for 
your project. Always refer to 
the unit materials and 
assessment instructions 
when preparing your own 
diagrams.


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 11 of 45

Example: 
The following is provided as 
an example of how a 
sequence diagram might look.
 
This example is for 
illustration only and may not 
directly match the 
requirements or guidance for 
your project. Always refer to 
the unit materials and 
assessment instructions 
when preparing your own 
diagrams.


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 12 of 45

Sequence Diagram
🧱
 Design Stage: Creating Your Initial Sequence Diagram
At the design stage, based on your:
● Initial Class Diagram
● Use Case Diagram
● Use Case Scenarios
You should create an initial sequence diagram that includes:
● 🧍
 Actor symbol – representing the external user or system initiating the interaction
● 🧩
 Object symbol – for each class or component involved
● 📶
 Lifeline symbol – to show the object's existence over time
● 🔁
 Message symbols – including:
○ Synchronous messages (solid arrow)
○ Asynchronous messages (open arrow)
○ Reply messages (dashed arrow)
👉
 These symbols help represent the flow of communication and interaction between actors and objects for a specific use case.
Practice on week 6 applied session!
  


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 13 of 45

Sequence Diagram
🛠
 Implementation Stage: Refining the Sequence Diagram
At the implementation stage, once your code and detailed class diagram are developed:
● Update your sequence diagram to include more concrete interactions.
● This version should show how each object interacts in detail, reflecting:
○ Actual method calls
○ Data passed between objects
○ Precise object behaviours
This helps bridge your design model with your working implementation, making it easier to validate and test your system 
architecture.
Practice on week 8 applied session!


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 14 of 45

Software Architecture


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 15 of 45

What is Architecture?*
A high-level model of a thing
– Describes critical aspects of the thing
– Understandable to many stakeholders
• architects, engineers, workers, managers, customers
– Allows evaluation of the thing’s properties before it is built
– Provides well understood tools and techniques for constructing the thing from its blueprint
Source: Software Architecture: An Introduction by Nenad Medvidovic
ilab.usc.edu/classes/2003cs597f/CS597.ppt


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 16 of 45

Software Architect 
16
Roles
– Design (A2)
– Document (A1 and A2)
– Assess
– Recover
– Maintain
Who is a software Architect?
https://www.youtube.com/watch?v=0fuEgmibJc4 
Adopted from: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 17 of 45

Architectural patterns


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 18 of 45

Architectural patterns
• Patterns are a means of representing, sharing and reusing knowledge.
• An architectural pattern is a stylized description of good design practice, 
which has been tried and tested in different environments.
• Patterns should include information about when they are and when they are 
not useful.
• Patterns may be represented using tabular and graphical descriptions.
18


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 19 of 45

Architectural patterns
• BCE
• MVC
• MVVM
• Layered (N-Tier) Architecture
• Client-Server Architecture
• Event-Driven Architecture
• Microservices Architecture
• Service-Oriented Architecture (SOA)
• Hexagonal Architecture (Ports and Adapters)
• Clean Architecture
19


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 20 of 45

 Boundary – Control – Entity Pattern 
The Boundary–Control–Entity (BCE) pattern is a software architectural design pattern used in Object-Oriented 
Programming (OOP) to structure and organise code based on responsibility separation.
It divides classes into three distinct types:
1. Boundary – interfaces with external actors (users, systems)
2. Control – manages the flow and logic of use cases
3. Entity – represents core business data and rules
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 21 of 45

 Why Do We Use BCE in OOP?
● To organise classes by their roles in the system
● To promote separation of concerns (UI vs logic vs data)
● To make designs easier to understand, maintain, and test
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 22 of 45

Benefits of Using the BCE Pattern
🔍
 Clarity of Responsibilities
🧪
 Testability
🔄
 Reusability
👥
 Team Collaboration
🧱
 Modularity
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 23 of 45

 Entity class
● Stores and manages business data and rules that persist over time.
● Often maps directly to objects or core domain concepts.
✅
 Stereotype: «entity»
✅
 Examples: User, Product, Order, Invoice
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 24 of 45

 Boundary class
● Represents the interface between the system and external actors (e.g. users, devices, systems).
● Handles inputs and outputs.
● Typically connected to UI elements, web forms, or APIs.
✅
 Stereotype: «boundary»
✅
 Examples: LoginForm, BookingPageUI, SensorInputHandler
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 25 of 45

Control class
● Manages the flow of data between boundary and entity classes.
● Contains the logic to coordinate use cases.
● Implements system behaviours and rules without holding persistent data.
✅
 Stereotype: «control»
✅
 Examples: PaymentProcessor, BookingController, LoginManager
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 26 of 45

Detailed class diagram 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 27 of 45

Object-Oriented (OO) Design
• Aim:  Design the product in terms of the classes extracted during OO 
Analysis
• Complete the class diagram
In other words, complete the initial class diagram to produce a detailed 
class diagram:
a) Determine attribute formats
b) Assign each method
27


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 28 of 45

Attributes:
The formats of the attributes can be directly deduaced from the analysis artifacts
Examples: 
• Dates
– U.S. format (mm/dd/yyyy)
– European format (dd/mm/yyyy)
• In both instances, 10 characters are needed!
• Maybe a Date type?
28


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 29 of 45

Methods
Assign each method
Q: How to find the operations?
29
• Responsibilities documented in the requirements and analysis artefacts.
• Examine the interaction diagrams for all scenarios


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 30 of 45

Methods
Q. How to decide which methods to associate 
with which class?
Answer:
Follow information hiding principle 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 31 of 45

Information Hiding
• Send flowers to your aunt in New Zealand
• Call 1-800-FLOWERS
– Where is 1-800-FLOWERS?
– Which Kiwi florist does the delivery?
• Hiding the implementation details from the 
caller! 
31


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 32 of 45

Access modifier: Public, private and protected
▪ Public – any other code can access directly.
▪ Private – only accessible directly by code within the class.
▪ Protected – subclasses can access directly.
▪ UML visibility prefixes 
- Private
+ Public 
# Protected
▪ Applies to both attributes and methods.
▪ Some languages (e.g. Java, C++) have facilities to enforce public, private, protected.
32


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 33 of 45

Assigning methods to classes
▪ By convention, for each attribute of a class:
– Mutator method: setAttribute
– Accessor method: getAttribute
Assign each method, either to a class or to a client that sends a message to an object of that 
class
1. If an operation is invoked by many clients of an object, assign the method to the object, not the 
clients
2. Responsibility Driven Design
– Client C sends message to Object O
– O is responsible for carrying out request
– C doesn’t (and can’t) know how
– When request carried out by O, control returns to C
 33


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 34 of 45

Detailed Class Diagram
• Decide on attribute types
• Determine methods by referring to 
• Interaction Diagrams  
• Prototype
• SRS and Dictionary of Abstractions
• Functional requirements 
• Etc….
• Assign class stereotypes (e.g., boundary, control, entity)
• Keep entity classes simple!
• Design issue? Next section!
34
Ref:  John, W. Satzinger, et al. Systems Analysis and Design in a Changing World, Cengage Learning, 2015. ProQuest Ebook Central, 


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 35 of 45

Design Issue
For Software engineering


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 36 of 45

36
Software Architect – When facing design issues:
*Adopted from: SE, Software Architecture, Hans van Vliet,  ©2008
• These are usually sub-problems of 
the overall design problem. 
• Each issue normally has several 
alternative solutions (or design 
options)
• The designer/architect makes a 
design decision to resolve each 
issue. 
– This process involves choosing 
the best option from among 
the alternatives. 
Designproblem
Sub problem 1(or issue 1) sub-problem 2(or issue 2)
DesignOption 2DesignOption 2
DesignOption 1DesignOption 1
Problem space
Decision space
Alternativesolutions Alternativesolutions
Decision =
best 
option
Decision =
best 
option


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 37 of 45

Design Issue: For Software engineering
• Look at different design decisions/ principle about system
– Keep it simple (KIS)
– Decomposition
– What kind of Coupling?
– What kind of Cohesion? 
– Whether to have Circular Dependencies?
37


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 38 of 45

Design Principles: Keep it Simple (KIS)*
• We need to aim for simplicity, but this requires hard work & experience
38
* Source: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg
YesNo


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 39 of 45

Design Principles: Decomposition*
Breaking problem into independent smaller parts (sub-systems)
– Each individual component is smaller, and therefore easier to understand 
– Parts can be replaced or changed without having to replace or extensively change other parts. 
– Separate people can work on separate parts 
39
* Source: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg
Inventory 
management 
System
Inventory stock 
module
Supplier stock 
moduleDistributor 
stock module
Inventory 
search module


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 40 of 45

Design Principles: Coupling* 
• Coupling is a measure of interdependency between 
modules.
40
* Source: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg
Yassss


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 41 of 45

Design Principles: Cohesion* 
• Cohesion is concerned with the relatedness within a module.  
41
* Source: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 42 of 45

Design Principles: No Circular Dependencies* 
• Callees must depend on caller, not vice versa 
• This violates an earlier design advice: Decomposition 
● Introduce abstraction layers or interfaces to invert 
dependencies.
● Apply principles like Dependency Inversion or 
Mediator Pattern to break the cycle.
42
* Source: Introduction to Software Architecture by Imed Hammouda, Chalmers | University of Gothenburg
Callers
Callee


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 43 of 45

OOP solution - SOLID 
Ref: https://www.linkedin.com/pulse/solid-principles-guide-better-software-design-code-khan--gj1xe


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 44 of 45

Summary： 
- Sequence diagram
- Software Architecture & Architecture patterns
- Detailed class diagram 
- Design issue


## Week 6 | Lecture Notes / Slides

**Source:** `Week6\Week 6_ Software Design and Modelling Part 2(2026).pdf`

**Unit:** Page 45 of 45

Thank you!


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 1 of 53

Week 7: Introduction to 
Software Quality Assurance 
and Testing
1


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 2 of 53

[No extractable text on this page]


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 3 of 53

LAST 
UPDATED
27/06/2022
Today’s Learning Objectives
By the end of this session, you should be able to
● Understand the importance of quality in software systems and its different quality attributes 
● Understand the concept of software quality assurance
● Describe software testing and the main activities around it
● Appreciate human aspects in software development
● Understand the difference of SQA and Testing approaches
3


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 4 of 53

LAST 
UPDATED
27/06/2022
Software Quality and Testing: What is it about?
It is all about Software Quality and Evaluating the quality of software!
● Software quality cannot be compromised.
● Software quality is the degree to which a product or a process meets requirements
● Software quality is a broad term, representing several quality attributes, including reliability, 
dependability, correctness, security, etc.
● Software testing is a set of techniques to find software bugs and faults.
● Software quality is everyone's responsibility. Not just software testers, but the whole software 
development team is responsible for the Quality of Software
● Both individual and team responsibility
4


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 5 of 53

LAST 
UPDATED
27/06/2022
Software Bugs Cost $2.84 Trillion Dollars Globally
https://news.microsoft.com/en-au/features/direct-costs-associated-with-cybersecurity-incidents-costs-australian-businesses-29-billion-per-annum/ 5


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 6 of 53

LAST 
UPDATED
27/06/2022
Nowadays, Software Evolves Extremely Fast
And, Software is Released Faster at a Massive Scale
How to effectively and efficiently assure the quality of software 
systems at the lowest operational cost?
6


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 7 of 53

LAST 
UPDATED
27/06/2022
Software Quality Assurance (SQA) is a set of activities and processes aimed at ensuring that software products 
meet specified quality standards (e.g., ISO 25010, SPICE or CMMI) and fulfill customer expectations.
Three Goals of SQA:
● Ensuring product has desired quality properties.
● Ensuring process by which product was built is of sufficient quality.
● Ensuring QA of product and process is of sufficient quality
Who cares about software quality?
A development process converts an idea into usable software. 
The three groups of people who care about the software’s quality are:  
- The software’s users, who apply this software to some problem.  
- The development team that creates the software.  
- The sponsors of the project, who are the people paying for the software’s creation. 
Software Quality Assurance (SQA)
7
http://www.davidchappell.com/writing/white_papers/The_Three_Aspects_of_Software_Quality_v1.0-Chappell.pdf


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 8 of 53

LAST 
UPDATED
27/06/2022
Software Quality can be defined as “the degree of conformance to 
explicit or implicit requirements and expectations”. 
● Functional Quality (Meeting the specified requirements) – 
the product’s compliance with functional (explicit) requirements and 
design specifications.
● Non-Functional/Structural Quality – the product’s inner 
characteristics and architecture, i.e. structural (implicit) 
requirements, e.g., usability, maintainability, understandability, 
efficiency, security, and ethics.
● Process Quality - a repeatable development process that reliably 
delivers quality software while meeting delivery dates 
and budgets
Software Quality and Three Most Important Aspects
8https://www.nan-labs.com/blog/quality-pyramid-software-development/


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 9 of 53

LAST 
UPDATED
27/06/2022
Four Components of Product Quality Management
9
● Quality planning is the process for ‘identifying which quality standards are relevant to the product and 
determining the procedures and techniques to satisfy them’.
● Quality assurance is the process of managing quality. It is a set of activities for ensuring quality in the 
processes by which products are developed.
● Quality control is a process which measures and determines the quality level of products.
● Quality improvement is a systematic, formal approach to the analysis of practice performance and efforts for 
the improvement of the performance.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 10 of 53

LAST 
UPDATED
27/06/2022
Software Quality Assurance Planning (SQAP)
Software quality assurance needs to be approached systematically
● Identify what the quality requirements actually are
● Explicitly specify activities, processes, and standards that will be employed
● Justify the sufficiency of the measures to provide the desired level of quality
All of the above comes together in Software Quality Assurance Plan (SQAP)
● SQAP defines the process for ensuring the product being built meets the defined quality requirements
Benefits of SQAP:
● Ensures that quality targets are clearly defined and understood
● Everybody involved in a project knows how software quality assurance is performed
● The required activities are no longer subject to opinion
● Enables judging about the correctness and effectiveness of the SQA measures
● Enables assessing whether SQA is being done according to the plan.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 11 of 53

LAST 
UPDATED
27/06/2022
Software Quality Assurance Planning (SQAP)
Key questions to answer in SQAP:
● Who is responsible for overseeing SQA activities?
● What SQA activities need to be performed on what (code or 
non code) artifacts, and what processes?
● Who needs to be involved in individual SQA activities?
● How extensive should SQA activities be (for instance, is there a 
numerical standard being followed)?
● What and how will software quality be measured?
● How will the results of SQA be made available to relevant 
stakeholders?


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 12 of 53

LAST 
UPDATED
27/06/2022
Software Quality Attributes: ISO/IEC 25010
Software Quality Attributes are features that facilitate the measurement of a software product’s performance by 
Software Testing professionals. ISO/IEC 25010 is one of the common standards that provides a framework for 
evaluating software quality (both functional and non-functional).
https://iso25000.com/index.php/en/iso-25000-standards/iso-25010
12


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 13 of 53

LAST 
UPDATED
27/06/2022
Functional Completeness
The functional completeness quality attribute is the measure of how well the system or a component meets all 
the stated requirements of the user. It measures the degree to which the system or a component includes all 
the features, functions, and capabilities required.
Functional Correctness
The functional correctness quality attribute is the measure of how accurate and reliable the system or a 
component is in performing its intended task. It tests the ability of the system or a component to follow the rules 
and specifications correctly.
Functional Appropriateness
The functional appropriateness quality attribute measures the degree to which the system or a component meets 
the user’s expectations. It evaluates the system’s or a component's ability to perform the tasks it is expected to 
do in a way that satisfies the user.
Functional Completeness, Correctness, Appropriateness
13


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 14 of 53

LAST 
UPDATED
27/06/2022
1. Usability. It is described as how the user is utilizing a system effectively and the ease of which users can 
learn to operate or control the system. The well-known principle of usability is KISS (Keep It Simple 
Stupid). Software applications should be user-friendly.
2. Reliability. It is the ability of a system to continue to keep operating over time.
3. Availability. It is the ratio of the available system time to the total working time it is required or expected to 
function.
4. Portability. It is the ability of a software application to run on numerous platforms such as data portability, 
hosting, viewing, etc.,
5. Testability. It shows how well the system or component facilitates to perform tests to determine whether 
the predefined test criteria have been met.
6. Scalability. It is the ability of a system to handle the demand for stress caused by increased usage without 
decreasing performance.
7. Flexibility. It is the ability of a system to adapt to future changes
Non-Functional Quality Attributes
14


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 15 of 53

LAST 
UPDATED
27/06/2022
Non-Functional Quality Attributes
8. Reusability. It is the use of existing software I more than one software with small or no change. It is a 
cost-efficient and time-saving quality attribute.
9. Maintainability. It is the ability of a software application to maintain easily and support changes 
cost-effectively.
10. Supportability. It is the ability of a system that satisfies necessary requirements and needs to identifying 
and solving problems.
11. Interoperability. It is the ability of two or more systems to communicate or exchange data easily and to 
use the data that has been exchanged.
12. Performance. It is the ability of a system in the form of responsiveness to various actions within a certain 
period of time
13. Security. It is the ability of a system to resist or block malicious or unauthorized attempts that destroy the 
system and at the same time provide access to legitimate users.
15Reference: https://www.softwaretestingmaterial.com/quality-attributes-in-software-architecture/


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 16 of 53

LAST 
UPDATED
27/06/2022
SQA and Testing Approaches
16
1. Validation and Verification 
2. Waterfall-Style SQA 
3. Shift Left Testing 
4. Test Driven Development
5. Agile Testing 
6. DevOps Testing


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 17 of 53

LAST 
UPDATED
27/06/2022
Verification and Validation 
Validation and Verification are the main elements of 
software quality assurance 
Verification: Are we building product right?
● The process of determining if the software is 
designed and developed as per the specified 
requirements.
● Ensures that an design artefacts and 
implementation conform to its specification.
● Activities: Code inspection, Code review, 
Walkthroughts, etc
Validation: Are we building the right product?
● The process of checking if the software has met the 
client’s true needs and expectations.
● Activities: Acceptance testing, Usability testing, etc.
 17
The V-Model in Software Development


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 18 of 53

LAST 
UPDATED
27/06/2022
Waterfall-Style SQA 
18
Limitations
● Silo with poor communication and 
collaboration
● Requirement change
● Don’t understand business domain 
and requirements
● Testing at the end
● Testers don’t involve early
● Only testers take responsibility


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 19 of 53

LAST 
UPDATED
27/06/2022
However, Majority of Defects Are Introduced Early 
But Detected Later!
https://medium.com/@ryancohane/financial-cost-of-software-bugs-51b4d193f107
https://deepsource.com/blog/exponential-cost-of-fixing-bugs/
19
How can we shift the QA 
process to the early 
phase of the software 
development?


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 20 of 53

LAST 
UPDATED
27/06/2022
Shift Left Testing 
The goal of shift left testing is to find bugs as early as 
possible. By doing this, developers can fix these bugs before 
they cause major problems. By finding bugs early on, 
companies can avoid the costly process of fixing these bugs 
after they have been deployed.
20


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 21 of 53

LAST 
UPDATED
27/06/2022
DevOps Testing
21
DevOps culture is a set of practices that reduce 
the barriers between
● Developers want to innovate and deliver faster
● Operations want to guarantee the stability/quality 
of production systems
However, in DevOps Testing, Testing is still a separate phase in the continuous loop.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 22 of 53

LAST 
UPDATED
27/06/2022
Collaborative testing practices that occur continuously, from 
inception to delivery and beyond, supporting frequent delivery 
of value for our customers. Testing activities focus on building 
quality into the product, using fast feedback loops to validate 
our understanding. The practices strengthen and support the 
idea of whole team responsibility for quality. 
— by Lisa Crispin+Janet Gregory —
● In Agile testing, testing is not a phase.
● Testing is one of the many activities in software 
development, along with coding, planning, design, 
architecture, operations, and more. 
Agile Testing
22


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 23 of 53

LAST 
UPDATED
27/06/2022
● With agile, it’s not only the testers or a quality assurance team who feel responsible for quality. 
● We don’t think of “departments,” we just think of the skills and resources we need to deliver the best 
possible product. 
● The focus of agile development is producing high-quality software in a time frame that maximizes its value 
to the business. 
● This is the job of the whole team, not just testers or designated quality assurance professionals.
Agile Testing is The Whole Team Responsibility for Quality!
23


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 24 of 53

LAST 
UPDATED
27/06/2022
Agile Testing Methodologies
24
Acceptance Test-Driven Development 
(ATDD)
Behavior-Driven Development (BDD) Exploratory Testing


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 25 of 53

LAST 
UPDATED
27/06/2022
Holistic Testing Strategies for Agile Teams (Agile Testing+DevOps)
25
Holistic Testing: Weave Quality Into Your Product, https://agiletestingfellow.com/download_mini_book
Testing done early in the cycle
Create shared understanding
Test to prevent defects
Test to find defects that 
escaped the build process
Learn from customers


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 26 of 53

LAST 
UPDATED
27/06/2022
26
Agile Testing Principles
1. Continuous testing in agile testing the testing is done continuously to be in pace with the development.
2. Continuous feedback while testing is performed continuously, testers also ensure to provide continuous feedback based 
on their testing to the developer, so that developers can make changes at the early stages.
3. Involving the whole team. Agile testing involves all testers, developers and business analysts testing the software.
4. Quick feedback. Agile testing offers continuous and quick feedback from the business teams. Getting early feedback 
reduces time delays because of delayed feedbacks and development.
5. High-level software quality since agile testing supports regular testing and feedback, the corrections are also done in the 
same iteration ensuring a higher level of software quality.
6. Less documentation. Agile supports reusable checklists and it focuses on current customer needs instead of broad, 
documented requirements and instructions.
7. Test-driven in agile testing. The product is evaluated at the time of implementation.
8. Customer satisfaction. In agile testing the customers are exposed to the software during the development only. It gives 
them the chance to adapt and update the requirement at the development phase only, ensuring higher satisfaction of the 
customers. 


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 27 of 53

LAST 
UPDATED
27/06/2022
Agile Testing Quadrants
27
The Agile testing quadrant divides the entire testing process 
into 4 parts. Among the 4 quadrants, the left 2 tell the testers 
which code to write and the right 2 quadrants help them 
understand the code better with the help of feedback to the 
left quadrants.
Quadrant 1 focuses on the quality of the code. It includes 
test cases and test components that are implemented by the 
testers.
Quadrant 2 contains business-driven test cases, focusing on 
customer requirements, e.g., testing scenarios which may 
occur and workflow, testing the user experience, performing 
pair testing.
Quadrant 3 provides feedback for the previous two phases.
Quadrant 4 focuses on the non-functional requirements of 
the code, such as performance, security, scalability, etc. 
https://dzone.com/articles/a-guide-to-agile-testing-for-better-software-quali


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 28 of 53

LAST 
UPDATED
27/06/2022
Introduction to Software 
Testing
28


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 29 of 53

LAST 
UPDATED
27/06/2022
Software Testing 
29


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 30 of 53

LAST 
UPDATED
27/06/2022
Software Testing
30
Software testing is the process of evaluating and 
verifying that a software product or application does 
what it is supposed to do. The benefits of testing 
include preventing bugs, reducing development costs 
and improving performance.   


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 31 of 53

LAST 
UPDATED
27/06/2022
Four Levels of Software Testing
1. Unit Testing
Unit testing is a 
software testing 
process for testing 
specific units, 
components, or 
software elements.
2. Integration Testing
Integration testing is 
conducted when 
different software 
components and 
modules are combined 
and tested as a group 
to make sure 
everything is ready for 
the next level.
3. System Testing
Testing the whole 
system to check its 
compliance with the 
given requirements, 
including 
non-functional 
requirements like 
performance, reliability, 
and security
4. Acceptance Testing
The final level of 
testing, conducted by 
the user or customer
The goal is to find out if 
the requirements have 
been met on delivery of 
the final product.
31


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 32 of 53

LAST 
UPDATED
27/06/2022
These terms are often used interchangeably, but they are not the same thing 
Fault (flaw): mistake in any phase of the software development process, e.g. design or implementation
Error (bug): runtime manifestation of a fault, symptom of an underlying problem, which may result in a failure
Failure: runtime manifestation of an error/bug external to the program, which makes it not meeting the criteria
The Goal of Testing is To Eliminate Fault vs Error vs Failure 
32
from IEEE Standard 729-1983, IEEE Standard Glossary of Software Engineering Terminology
https://ieeexplore.ieee.org/document/7435207


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 33 of 53

LAST 
UPDATED
27/06/2022
Fault vs Error vs Failure 
33
Example 1: Data validation in a form submission which asks about Age of the user
● Error: The form accepts negative values for age
● Failure: The form submission crashes when the user inputs negative values for age
Example 2: Payment processing feature in an e-commerce application
When “Place Order” button is clicked,
● Error: the system calculates the total amount due incorrectly, but it proceeds to the payment transaction.
● Failure: the system encounters and internal server error and fails to complete the payment transaction.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 34 of 53

LAST 
UPDATED
27/06/2022
34


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 35 of 53

LAST 
UPDATED
27/06/2022
Testing is Hard and Complex! 
● Software is complex!
● Requirements are subject to change
● Small changes can have huge 
repercussions
● Time and resources are limited, 
including expert human resources
● Lack of access to real-world 
environments
● Difficulty in reproducing errors
● Some quality requirements are difficult 
to specify in an unambiguous way 35


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 36 of 53

LAST 
UPDATED
27/06/2022
How to Test? and What to Test?
36


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 37 of 53

LAST 
UPDATED
27/06/2022
A Journey to Test Software
37


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 38 of 53

LAST 
UPDATED
27/06/2022
         (Step 1) Requirement Analysis (Functional or Non-Functional)
38
https://jelvix.com/blog/user-stories-acceptance-criteria
Example Requirements for A Mobile Banking App
User Registration and Authentication:
FR1: Users should be able to register for the mobile banking 
app using their personal information and create a secure 
login.
FR2: Authentication mechanisms such as passwords, PINs, 
or biometrics (fingerprint, face recognition) should be 
implemented to ensure secure access.
Account Management:
FR3: Users should be able to view their account details, 
including balances, transaction history, and statements.
FR4: The app should support multiple account types such as 
savings, checking, credit cards, loans, etc.
FR5: Users should be able to perform actions like fund 
transfers between accounts, bill payments, and request 
account statements.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 39 of 53

LAST 
UPDATED
27/06/2022
        Example Test Planning Documentation
39


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 40 of 53

LAST 
UPDATED
27/06/2022
● Requirement (used in Waterfall) describes what customers 
exactly need, which is the same as User Story in Agile or 
SCRUM.
● The user story defines the requirement for any functionality or 
feature, while the Acceptance Criteria defines the 
‘Definition of Done (DoD)’ for the user story or the 
requirement.
● User Story: As a <user role/customer, I want to < goal to be 
accomplished> so that I can <reason of the goal>. 
● The Definition of Done (DoD) is a set of criteria that a user 
story or product backlog item must meet to be considered 
complete in Scrum.
        From Requirement/User Story To Acceptance Criteria
40
https://jelvix.com/blog/user-stories-acceptance-criteria


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 41 of 53

LAST 
UPDATED
27/06/2022
FR1: Users should be able to 
register for the mobile banking app 
using their personal information and 
create a secure login.
User Story: As an end user, I want 
to register for the mobile banking 
app using my personal information 
and create a secure login so that I 
can access my account securely.
         Let’s Write an Acceptance Criteria
41
Example 1
1. The mobile banking app should provide a registration feature where users can enter their personal information, such as 
full name, email address, and contact number.
2. The app should validate the entered information and display appropriate error messages if any required fields are 
missing or if the input format is incorrect.
3. Upon successful registration, the user should receive a verification email or SMS containing a secure link or code to 
verify their account.
4. The app should securely store the user's personal information and encrypt sensitive data, such as passwords and other 
confidential details.
5. The login feature should allow users to enter their registered email address or username and password to access their 
account.
6. The app should validate the login credentials and display an appropriate error message if the entered information is 
incorrect.
7. Implement a secure authentication mechanism, such as two-factor authentication (2FA) or biometric authentication 
(fingerprint, face recognition), to provide an additional layer of security for user logins.
8. The app should securely handle any errors or exceptions that may occur during the registration and login processes and 
display user-friendly error messages when necessary.
9. Provide a "Forgot Password" functionality that allows users to reset their password securely in case they forget it. This 
should involve a secure verification process to confirm the user's identity before allowing a password reset.
10. The app should have proper session management to maintain the user's login state securely and automatically log them 
out after a period of inactivity.
11. Ensure that the registration and login processes adhere to applicable data protection and privacy regulations, such as 
GDPR or CCPA.
Write an Acceptance Criteria


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 42 of 53

LAST 
UPDATED
27/06/2022
FR3: Users should be able to view 
their account details, including 
balances, transaction history, and 
statements.
User Story: As an end user, I want 
to view their account details, 
including balances, transaction 
history, and statements so that I 
can keep track of my financial 
activities.
         Let’s Write an Acceptance Criteria
42
Example 2
1. The mobile banking app should provide a dedicated section or page where users can view their account details.
2. Users should be able to see the current balance of each linked account, including savings, checking, credit cards, loans, 
and any other relevant accounts.
3. The account balance displayed should be accurate and reflect real-time updates.
4. The app should provide a transaction history feature that allows users to view a chronological list of their past 
transactions, including deposits, withdrawals, transfers, and bill payments.
5. The transaction history should display key details for each transaction, such as date, time, transaction type, amount, and 
any relevant transaction reference or description.
6. Users should be able to sort and filter their transaction history based on various criteria, such as date range, transaction 
type, or account.
7. The app should support pagination or scrolling to allow users to navigate through their transaction history efficiently, 
especially if there is a large number of transactions.
8. Users should have the option to view or download their account statements, which provide a summary of their financial 
activities within a specific period.
9. The account statements should be presented in a clear and readable format, including essential information such as 
opening and closing balances, transaction details, and cumulative totals.
10. The app should support the ability to search for specific transactions within the transaction history or account statements 
based on keywords, dates, or transaction amounts.
11. Ensure that the account details, balances, transaction history, and statements are presented securely and are only 
accessible by the authorized user.
12. Implement appropriate data protection measures to ensure the confidentiality and integrity of the user's financial 
information.
13. The app should be responsive and provide a smooth scrolling and loading experience, even with a large number of 
transactions or account statements.
Write an Acceptance Criteria


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 43 of 53

LAST 
UPDATED
27/06/2022
        Requirement Traceability Matrix (RTM)
● A requirement traceability matrix (RTM) is a tool used to ensure that each requirement has a 
corresponding test case and that all test cases are linked to their respective requirements. 
● It helps in tracking the progress of requirements and ensures that they are adequately tested. 
● Here's a simplified version of a requirement traceability matrix for a mobile banking app:
● Other columns: Precondition, Steps, Expected results, Actual results, Defect ID
43


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 44 of 53

LAST 
UPDATED
27/06/2022
         (Step 2) Test Planning
44
A detailed document that catalogs the test strategies, objectives, schedule, estimations, deadlines, and 
resources required to complete that project.
● The content maybe different depending on the project (what kind of software, size, etc)
● A blueprint for running the tests needed to ensure the software is working correctly – controlled 
by test managers
Why is it needed?
● To maximize the effectiveness of resources spent on testing, a systematic approach is required
● Testing should be planned and organized
● Testing should be documented: Typically asked by the customer


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 45 of 53

LAST 
UPDATED
27/06/2022
        How to make a test plan?
45


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 46 of 53

LAST 
UPDATED
27/06/2022
        How to make a test plan?
46


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 47 of 53

LAST 
UPDATED
27/06/2022
         (Step 3) Test Design = Design Test Cases
47
1. Test Case ID is a unique ID to represent them
2. Test Description should detail what unit, feature, or function 
is being tested or what is being verified.
3. Assumptions and Pre-Conditions: any conditions to be met 
before test case execution. One example would be requiring a 
valid Outlook account for a login.
4. Test Input: The variables and their values in the test case. 
For an email login, it would be the username and password 
for the account.
5. Steps to be Executed: For example, 
a. Open email server web page.
b. Enter username.
c. Enter password.
d. Click “Enter” or “Login” button.
6. Expected Output: The output expected after executing the 
test case 
7. Actual Output: The actual output 
8. Pass/Fail: Same outputs = Pass, Different outputs = Failhttps://www.parasoft.com/blog/how-to-write-test-cases-for-software-examples-tutorial/


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 48 of 53

LAST 
UPDATED
27/06/2022
48
         Example Test Case Document


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 49 of 53

LAST 
UPDATED
27/06/2022
Software development cycles require execution of same test suite repeatedly.
The goal is to reduce the number of test cases to be run manually
● Manual testing of all workflows is time, labour and cost intensive
● Manual testing is slow, can become boring and hence, error-prone
Test automation tools make it possible to record a test suite and re-play it as 
required
● Once a test suite is automated, no human intervention is required
Which test cases to automate?
● High risk, business critical test cases
● Test cases that are repeatedly executed
● Test cases that are tedious or difficult to perform manually
● Test cases which are time-consuming
49
         (Step 4) Test Execution and Defect Reporting
Test Automation is 
needed.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 50 of 53

LAST 
UPDATED
27/06/2022
50
         Test Automation Tools


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 51 of 53

LAST 
UPDATED
27/06/2022
51
         Defect Reporting
Issue tracking systems are a software for 
managing issues, for example,
● Atlassian JIRA
● BugZilla
● GitHub
Why we need ITS?
● Recording and archiving
● Tracking when/who/how to fix defects
● Knowledge sharing
● Lessons learned!


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 52 of 53

LAST 
UPDATED
27/06/2022
52
         How to write a bug report effectively?
1. Title: Briefly describe the bug, i.e. "Calculator: incorrect result of multiplication". Try to be 
concise, but specific here.
2. Steps to reproduce the bug: Describe what actions you took before you encountered a 
bug. It can look something like this:
a. Go to ExampleURL.com
b. Click button A
c. Select option B
d. Type "123"
e. Click Enter
3. Resulting and expected behaviour: Result of operation "2x2" should be 4. In reality it is 5.
4. Screen recording or screenshot [If relevant]
5. Technical data, e.g., console logs and network data
6. System information
7. Test Data [If relevant]
8. Impact [if known]
How to write a bug report effectively: examples and templates, https://birdeatsbug.com/blog/bug-report-template
Zimmermann, Thomas, et al. "What makes a good bug report?." IEEE Transactions on Software Engineering 36.5 (2010): 618-643.


## Week 7 | Lecture Notes / Slides

**Source:** `Week7\Week 7 - Introduction to Software Quality and Testing.pdf`

**Unit:** Page 53 of 53

LAST 
UPDATED
27/06/2022
53
         An Example of JIRA, GitHub, GitLab Issue Report


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 1 of 31

Week 8: Test-Driven 
Development, Unit Testing, 
Code Coverage
1


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 2 of 31

Unit Learning Outcomes
1. Describe and differentiate the various phases of the SDLC, including requirements gathering, design, 
implementation, testing, deployment, and maintenance; 
2. Design and document software architecture using appropriate diagrams and notations; 
3. Implement a maintainable software system using Object-Oriented Principles (OOP); 
4. Implement and execute software testing strategies to ensure the reliability and functionality 
correctness of the developed software; 
5. Effectively work and communicate in team-based software development projects; 
6. Identify ethical issues in software engineering including intellectual property, privacy, and security, and 
adhere to professional standards and practices.
2


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 3 of 31

[No extractable text on this page]


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 4 of 31

LAST 
UPDATED
27/06/2022
By the end of this session, you should be able to
● Understand the concept of Test-Driven Development and unit testing
● Write unit testing in Java
● Write unit testing in Python
● Implement and execute unit testing to ensure the reliability and functionality correctness of the developed 
software
Today’s Learning Outcomes


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 5 of 31

LAST 
UPDATED
27/06/2022
Test Driven Development (TDD)
A software development approach in which:
● Test cases are developed before the coding starts
● Test cases specify and validate what the code will do
● For each functionality:
○ Test cases are created first
○ If test fails (which is the case before the coding starts!), the 
new code is written in order to pass the test
● Helps to avoid code duplication
○ A small amount of code is written each time in order to 
pass the test
● Also called: Test First Development
 https://www.guru99.com/test-driven-development.html
5


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 6 of 31

LAST 
UPDATED
27/06/2022
Test Driven Development (TDD)
● Kent Beck said “Test-first code tends to be more cohesive and less coupled than code in which testing isn’t a 
part of the intimate coding cycle” [2] 
● “If you can’t write a test for what you are about to code, then you shouldn’t even be thinking about coding” [2]
● Unit tests developed FIRST before the code
● Test-driven development: Write tests, then write code to pass them. 
● Imagine that we'd like to add a method addition to our Calculator class, 
○ we would write a testcase: 2+2 = 4.
○ then, once we do implement the addition method, 
we'll know if it works or not.


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 7 of 31

LAST 
UPDATED
27/06/2022
Benefits of Test-Driven Development
● Instant Feedback 
○ Developer knows instantly if new code works and if it interferes with existing code
● Better Development Practices 
○ Encourages the programmers to decompose the problem into manageable, formalized programming 
tasks
○ Provides context in which low-level design decisions are made
○ By focusing on writing only the code necessary to pass tests, designs can be cleaner and clearer than 
is often achieved by other methods [4]


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 8 of 31

LAST 
UPDATED
27/06/2022
● Quality Assurance 
○ Having up-to-date tests in place ensures a certain level of quality
○ Enables continuous regression testing
○ TDD practices drive programmers to write code that is automatically testable
○ Whenever a software defect is found, unit test cases are added to the test suite prior to fixing the code 
● Lower Rework Effort 
○ Since the scope of a single test is limited, when the test fails, rework is easier 
○ Eliminating defects early in the process usually avoids lengthy and tedious debugging later in the 
project
○ “Cost of Change” is that the longer a defect remains the more difficult and costly to remove
Benefits of Test-Driven Development


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 9 of 31

LAST 
UPDATED
27/06/2022
● Counterproductive and hard to learn
○ Difficult in Some Situations 
■ GUIs, Relational Databases, Web Service 
■ Requires mock objects 
● TDD does not often include an upfront design
○ Focus is on implementation and less on the logical structure
● Difficult to write test cases for hard-to-test code 
○ Requires a higher level of experience from programmers
● TDD blurs distinct phases of software development 
○ design, code and test
Limitations of Test-Driven Development
Additional Readings
[1] Erdogmus, Hakan; Morisio, Torchiano. On the Effectiveness of T est-first Approach to Programming. Proceedings of the IEEE Transactions on Software Engineering, 31(1). January 2005. (NRC 47445). Retrieved on 2008-01-14.
[2] George, Boby; Williams, Laurie. A Structured experiment of test-driven development.    2003.
[3] E.M. Maximilien, L. Williams; Assessing test-development at IBM, presented at International Conference of Software Engineering, Portland, OR, 2003.
[4] Beck, K. Test-Driven Development by Example, Addison Wesley, 2003 


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 10 of 31

LAST 
UPDATED
27/06/2022
Unit Testing
Unit testing is a software development process in which the smallest testable parts of an 
application, called units, are individually scrutinized for proper operation.
Purpose of Unit Testing
● To verify the accuracy of a section of code
● To have separate independent sections of a code
● To locate and address bugs early in software development
● To increase the programmer’s understanding of the code base 
● To be able to effect changes easily
● To make code reusability more feasible


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 11 of 31

LAST 
UPDATED
27/06/2022
Unit Testing
● Try to ensure that the functionality of each component works in isolation
○ Unit Test a car: Wheels work. Steering wheel works....
○ Integration Test a car: Steering wheel turns the wheels....
○ System Test a car: Driving down the highway with the air conditioning on works....
● Why? How is this beneficial?
○ Validating each individual piece could reduce errors when integrating the pieces 
together later


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 12 of 31

LAST 
UPDATED
27/06/2022
        Design Test Cases
12
1. Test Case ID is a unique ID to represent them
2. Test Description should detail what unit, feature, or function 
is being tested or what is being verified.
3. Assumptions and Pre-Conditions: any conditions to be met 
before test case execution. One example would be requiring a 
valid Outlook account for a login.
4. Test Input: The variables and their values in the test case. 
For an email login, it would be the username and password 
for the account.
5. Steps to be Executed: For example, 
a. Open email server web page.
b. Enter username.
c. Enter password.
d. Click “Enter” or “Login” button.
6. Expected Output: The output expected after executing the 
test case 
7. Actual Output: The actual output 
8. Pass/Fail: Same outputs = Pass, Different outputs = Failhttps://www.parasoft.com/blog/how-to-write-test-cases-for-software-examples-tutorial/


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 13 of 31

LAST 
UPDATED
27/06/2022
Different types of Assertions in Java
● assertEquals(expected, actual)
● assertEquals(message, expected, actual)
● assertEquals(expected, actual, delta)
● assertEquals(message, expected, actual, delta) 
● assertTrue(condition)
● assertTrue(message, condition) 
● assertFalse(condition)
● assertFalse(message, condition)
● assert(Not)Null(object)
● assert(Not)Null(message, object)
● assert(Not)Same(expected, actual)
● assert(Not)Same(message, expected, actual)
● Reference: https://junit.org/junit4/javadoc/4.13/org/junit/Assert.html


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 14 of 31

LAST 
UPDATED
27/06/2022
What should be tested?
● Positive Testing 
○ This tests the application's positive scenarios, i.e., it verifies the system behaves correctly when 
given valid input. 
○ Example: For a login function, provide the correct username and password to ensure successful 
login. 
● Negative Testing 
○ This tests the application's negative scenarios. It ensures the system can handle invalid input 
gracefully. 
○ Example: For the same login function, provide an incorrect password. The system should display an 
error message without crashing. 
● Boundary Testing: 
○ This checks the system's response at the boundary values of accepted input. 
○ Example: If an age field accepts values between 1 and 100, test with values 0, 1, 100, and 101.


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 15 of 31

LAST 
UPDATED
27/06/2022
● State-based Testing 
○ This tests the system based on its different states and transitions. 
○ Example: For an online store, ensure that adding an item transitions a shopping cart from 'empty' to 
'has items'. 
● Exploratory Testing 
○ Instead of predefined plans or scripts, testers explore the application to find defects. 
○ Example: A tester goes through a new feature to understand its behavior and look for 
inconsistencies. Each type of unit test targets specific aspects of software functionality. This helps 
developers catch a wide range of issues. Properly implementing these tests increases software 
reliability.
What should be tested?


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 16 of 31

LAST 
UPDATED
27/06/2022
First, Design Test Scenarios, Then Write Test Cases
● A test scenario is a high-level description of what should be tested. It outlines the functionality or feature to be 
tested and the conditions under which it will be tested.
● A test case is a detailed set of conditions or actions performed on a system to verify its functionality or behavior.
Requirement: Let’s test a username (email address) & password (4 digits) login function. 
Test Scenarios/Test Description: 
1. Valid username & valid password: Test case #1 = (aa@gmail.com, 1234)
2. Valid username & invalid password: Test case #2 = (aa@gmail.com, 123)
3. Invalid username & valid password: Test case #3 = (aa, 1234)
4. Invalid username & invalid password: Test case #4 = (aa, 123)


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 17 of 31

LAST 
UPDATED
27/06/2022
Goal: To ensure that the patient records system is culturally sensitive to the 
needs and preferences of indigenous people.
Requirement: The patient records should record demographic data relevant 
to indigenous populations. Australia’s Indigenous peoples are two distinct 
cultural groups made up of Aboriginal and Torres Strait Islander peoples. 
Test Scenarios/Test Description: 
1. Positive Scenarios:
○ Yes, Aboriginal.
○ Yes, Torres Strait Islander.
○ Both Yes for Aboriginal and Torres Strait Islander.
○ No.
2. Negative Scenarios
○ No. and Yes, Aboriginal.
○ No. and Yes, Torres Strait Islander.
○ No and Both Yes for Aboriginal and Torres Strait Islander.
Example 1: Testing an eHealth application (patient records)


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 18 of 31

LAST 
UPDATED
27/06/2022
Example 2: Gym Eligibility
Gym Eligibility Specification: 
Return True if a person age (integer) is between 18-65, or False otherwise. 
Possible Categories: Age < 0, 0 <= Age < 18, 18 <= Age <= 65, Age > 65 
Test Scenarios/Test Cases: 
- Negative Scenario: Age(-5) = False (Invalid, age cannot be negative) 
- Positive Scenario: Age(10) = False (Valid, falls in the range 0-17) 
- Positive Scenario: Age(25) = True (Valid, falls in the range 18-65) 
- Positive Scenario: Age(75) = False (Valid, falls in the range 65+)


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 19 of 31

LAST 
UPDATED
27/06/2022
Effective Test Case: Minimize tests and maximize coverage


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 20 of 31

LAST 
UPDATED
27/06/2022
● JUnit is the most popular Java unit testing framework. An open-source framework, it’s used to write and run 
repeatable automated tests.
● The Anatomy of a JUnit
Unit Testing in Java: (Step 1) Write a JUnit Test Case
Method to be tested Test Method
Import JUnit classes/packages
Create a Test class
Create a Test method
@Test annotation
Initial class/variables
Write assertionshttps://edstem.org/au/courses/16863/lesson
s/54685/slides/371362


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 21 of 31

LAST 
UPDATED
27/06/2022
Unit Testing in Java: (Step 2) Executing JUnit
To execute JUnit, type ‘bash run.sh’ in EdStem’s terminal
How many test methods found?
How many test methods are successfully executed?
How many test methods are failed to execute?


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 22 of 31

LAST 
UPDATED
27/06/2022
Unit Testing in Java: (Step 3) Open a coverage report
Click here to expand the file directory
Click ‘report’
Right click at ‘index.html’, then click 
“Open in Web Preview”
● Code Coverage determines which lines of code 
your tests have exercised and which they have not 
● Allows you to detect if your unit tests (or system 
tests) are adequately covering all possibilities or not 


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 23 of 31

LAST 
UPDATED
27/06/2022
Unit Testing in Java: (Step 4) Check the coverage report
Click here to expand the coverage report details
Coverage percentage


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 24 of 31

LAST 
UPDATED
27/06/2022
Let’s practice more together!
● Task 1: Please extend the code with the subtraction (a-b) and write the test case to achieve 
100% coverage.
● Task 2: Please extend the code with the multiplication (a*b) and write the test case to achieve 
100% coverage.
● Task 3: Please extend the code with the division (a/b) and write the test case to achieve 100% 
coverage.
○ Have you considered the case when when divided by zero?


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 25 of 31

LAST 
UPDATED
27/06/2022
unittest, also known as PyUnit, is a more comprehensive testing framework for writing unit tests in Python.
● It provides a full set of testing features, such as test fixtures, test discovery, and test suites, making it 
suitable for complex test scenarios.
● Test cases in unittest are written in separate test classes that inherit from unittest.TestCase.
● Test methods within the test classes are identified by their names starting with "test_," and each test 
case can have multiple test methods.
● unittest allows you to set up preconditions and clean up after each test, making it easier to isolate 
and control the test environment.
● A unittest test case is a specially named method in a subclass of unittest's TestCase class. All test 
methods must begin with the word 'test'.
● Pytest automatically discovers test files and test cases without requiring explicit subclassing or 
naming conventions. Unittest, on the other hand, follows a stricter discovery mechanism.
Unit Testing in Python: What is PyUnit?
https://edstem.
org/au/courses
/21519/lessons
/74137/slides/4
99556


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 26 of 31

LAST 
UPDATED
27/06/2022
● PyUnit is the most popular Python unit testing framework. An open-source framework, it’s used to write and run 
repeatable automated tests.
● The Anatomy of a PyUnit
Unit Testing in Python: (Step 1) Write a PyUnit Test Case
Method to be tested
Test Method
Import unittest library Create a Test class
Create a Test method
Write assertions
https://edstem.org/au/courses/21519/lesson
s/74137/slides/499556


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 27 of 31

LAST 
UPDATED
27/06/2022
Unit Testing in Python: (Step 2) Check Code Coverage
Execute the test file
Go to your EdStem's terminal and Click the "Run" button to execute PyUnit. 
Coverage percentage


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 28 of 31

LAST 
UPDATED
27/06/2022
Different types of Assertions in Python


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 29 of 31

LAST 
UPDATED
27/06/2022
Code coverage shows the proportion of the code that is covered by the test cases, both manually and with the use of 
selenium or another test automation framework.
● Code coverage is primarily performed at the unit testing level. Unit tests are created by developers, thus giving 
them the best advantage from which to decide what tests to include in unit testing. At this point, code coverage 
answers several questions, such as:
○ Are there enough tests in the unit test suite?
○ Do more tests need to be added?
● Types of code coverage:
○ Function (Was a particular function called?)
○ Statement (Was a particular line of code executed?)
○ Branch (Was an edge in the program executed?)
○ Other - Increasingly expensive to calculate
Code Coverage 


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 30 of 31

LAST 
UPDATED
27/06/2022
Summary
● Unit testing is discussed in a practical way
○ Doctest
○ Unittest framework
● You learned how to write your own tests
● Continuous Integration introduced as the development approach in the Agile manifesto
● You learned to practice CI using GitLab 101


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Week 8 -  Test-Driven Development, Unit Testing, Code Coverage.pdf`

**Unit:** Page 31 of 31

LAST 
UPDATED
27/06/2022
Thank you!


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Module coupling and cohesion.pptx.pdf`

**Unit:** Page 1 of 54

Overview
▪ What is a Module?
▪ Module cohesion and module coupling
▪ Different degrees of cohesion and coupling
1


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Module coupling and cohesion.pptx.pdf`

**Unit:** Page 2 of 54

2 Yiwei Zhong
What is a module?
▪ A lexically contiguous sequence of program statements, 
bounded by boundary elements, with an aggregate 
identifier
    lexically contiguous = A “posh” way of saying block of 
code


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Module coupling and cohesion.pptx.pdf`

**Unit:** Page 3 of 54

3 Yiwei Zhong
What is a module?
▪ A lexically contiguous sequence of program statements, 
bounded by boundary elements, with an aggregate 
identifier
▪ Boundary element examples:
 { ... } 
begin end
*Python is using indentation as boundary element


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Module coupling and cohesion.pptx.pdf`

**Unit:** Page 4 of 54

4 Yiwei Zhong
What is a module?
▪ A lexically contiguous sequence of program 
statements, bounded by boundary elements, with an 
aggregate identifier
   aggregate identifier = A name for the collection of 
functionalities (Name of class in Java/Python 
context)


## Week 8 | Lecture Notes / Slides

**Source:** `Week8\Module coupling and cohesion.pptx.pdf`

**Unit:** Page 5 of 54

5 Yiwei Zhong
What is a module?
▪ A lexically contiguous sequence of 
program statements, bounded by 
boundary elements, with an aggregate 
identifier
▪ For example:
public class MyProgram
{
   public static void main(String args[])       
   { 
   System.out.println(
          “I am printing the first 
line”);
   } 
 }
