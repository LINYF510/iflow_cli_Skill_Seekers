# Mermaid - Syntax

**Pages:** 27

---

## Architecture Diagrams Documentation (v11.1.0+) ​

**URL:** https://mermaid.js.org/syntax/architecture.html

**Contents:**
- Architecture Diagrams Documentation (v11.1.0+) ​
- Example ​
      - Code:
- Syntax ​
  - Groups ​
  - Services ​
  - Edges ​
    - Edge Direction ​
    - Arrows ​
    - Edges out of Groups ​

In the context of mermaid-js, the architecture diagram is used to show the relationship between services and resources commonly found within the Cloud or CI/CD deployments. In an architecture diagram, services (nodes) are connected by edges. Related services can be placed within groups to better illustrate how they are organized.

The building blocks of an architecture are groups, services, edges, and junctions.

For supporting components, icons are declared by surrounding the icon name with (), while labels are declared by surrounding the text with [].

To begin an architecture diagram, use the keyword architecture-beta, followed by your groups, services, edges, and junctions. While each of the 3 building blocks can be declared in any order, care must be taken to ensure the identifier was previously declared by another component.

The syntax for declaring a group is:

creates a group identified as public_api, uses the icon cloud, and has the label Public API.

Additionally, groups can be placed within a group using the optional in keyword

The syntax for declaring a service is:

creates the service identified as database1, using the icon database, with the label My Database.

If the service belongs to a group, it can be placed inside it through the optional in keyword

The syntax for declaring an edge is:

The side of the service the edge comes out of is specified by adding a colon (:) to the side of the service connecting to the arrow and adding L|R|T|B

creates an edge between the services db and server, with the edge coming out of the right of db and the left of server.

creates a 90 degree edge between the services db and server, with the edge coming out of the top of db and the left of server.

Arrows can be added to each side of an edge by adding < before the direction on the left, and/or > after the direction on the right.

creates an edge with the arrow going into the gateway service

To have an edge go from a group to another group or service within another group, the {group} modifier can be added after the serviceId.

creates an edge going out of groupOne, adjacent to server, and into groupTwo, adjacent to subnet.

It's important to note that groupIds cannot be used for specifying edges and the {group} modifier can only be used for services within a group.

Junctions are a special type of node which acts as a potential 4-way split between edges.

The syntax for declaring a junction is:

By default, architecture diagram supports the following icons: cloud, database, disk, internet, server. Users can use any of the 200,000+ icons available in iconify.design, or add other custom icons, by registering an icon pack.

After the icons are installed, they can be used in the architecture diagram by using the format "name:icon-name", where name is the value used when registering the icon pack.

**Examples:**

Example 1 (swift):
```swift
group {group id}({icon name})[{title}] (in {parent id})?
```

Example 2 (unknown):
```unknown
group public_api(cloud)[Public API]
```

Example 3 (unknown):
```unknown
group private_api(cloud)[Private API] in public_api
```

Example 4 (unknown):
```unknown
service {service id}({icon name})[{title}] (in {parent id})?
```

---

## Block Diagrams Documentation ​

**URL:** https://mermaid.js.org/syntax/block.html

**Contents:**
- Block Diagrams Documentation ​
- Introduction to Block Diagrams ​
      - Code:
  - Definition and Purpose ​
  - General Use Cases ​
  - Simple Block Diagrams ​
    - Basic Structure ​
      - Code:
  - Defining the number of columns to use ​
    - Column Usage ​

Block diagrams are an intuitive and efficient way to represent complex systems, processes, or architectures visually. They are composed of blocks and connectors, where blocks represent the fundamental components or functions, and connectors show the relationship or flow between these components. This method of diagramming is essential in various fields such as engineering, software development, and process management.

The primary purpose of block diagrams is to provide a high-level view of a system, allowing for easy understanding and analysis without delving into the intricate details of each component. This makes them particularly useful for simplifying complex systems and for explaining the overall structure and interaction of components within a system.

Many people use mermaid flowcharts for this purpose. A side-effect of this is that the automatic layout sometimes move shapes to positions that the diagram maker does not want. Block diagrams use a different approach. In this diagram we give the author full control over where the shapes are positioned.

Block diagrams have a wide range of applications across various industries and disciplines. Some of the key use cases include:

Software Architecture: In software development, block diagrams can be used to illustrate the architecture of a software application. This includes showing how different modules or services interact, data flow, and high-level component interaction.

Network Diagrams: Block diagrams are ideal for representing network architectures in IT and telecommunications. They can depict how different network devices and services are interconnected, including routers, switches, firewalls, and the flow of data across the network.

Process Flowcharts: In business and manufacturing, block diagrams can be employed to create process flowcharts. These flowcharts represent various stages of a business or manufacturing process, helping to visualize the sequence of steps, decision points, and the flow of control.

Electrical Systems: Engineers use block diagrams to represent electrical systems and circuitry. They can illustrate the high-level structure of an electrical system, the interaction between different electrical components, and the flow of electrical currents.

Educational Purposes: Block diagrams are also extensively used in educational materials to explain complex concepts and systems in a simplified manner. They help in breaking down and visualizing scientific theories, engineering principles, and technological systems.

These examples demonstrate the versatility of block diagrams in providing clear and concise representations of complex systems. Their simplicity and clarity make them a valuable tool for professionals across various fields to communicate complex ideas effectively.

In the following sections, we will delve into the specifics of creating and manipulating block diagrams using Mermaid, covering everything from basic syntax to advanced configurations and styling.

Creating block diagrams with Mermaid is straightforward and accessible. This section introduces the basic syntax and structure needed to start building simple diagrams. Understanding these foundational concepts is key to efficiently utilizing Mermaid for more complex diagramming tasks.

At its core, a block diagram consists of blocks representing different entities or components. In Mermaid, these blocks are easily created using simple text labels. The most basic form of a block diagram can be a series of blocks without any connectors.

Example - Simple Block Diagram: To create a simple block diagram with three blocks labeled 'a', 'b', and 'c', the syntax is as follows:

This example will produce a horizontal sequence of three blocks. Each block is automatically spaced and aligned for optimal readability.

While simple block diagrams are linear and straightforward, more complex systems may require a structured layout. Mermaid allows for the organization of blocks into multiple columns, facilitating the creation of more intricate and detailed diagrams.

Example - Multi-Column Diagram: In scenarios where you need to distribute blocks across multiple columns, you can specify the number of columns and arrange the blocks accordingly. Here's how to create a block diagram with three columns and four blocks, where the fourth block appears in a second row:

This syntax instructs Mermaid to arrange the blocks 'a', 'b', 'c', and 'd' across three columns, wrapping to the next row as needed. This feature is particularly useful for representing layered or multi-tiered systems, such as network layers or hierarchical structures.

These basic building blocks of Mermaid's block diagrams provide a foundation for more complex diagramming. The simplicity of the syntax allows for quick creation and iteration of diagrams, making it an efficient tool for visualizing ideas and concepts. In the next section, we'll explore advanced block configuration options, including setting block widths and creating composite blocks.

Building upon the basics, this section delves into more advanced features of block diagramming in Mermaid. These features allow for greater flexibility and complexity in diagram design, accommodating a wider range of use cases and scenarios.

In more complex diagrams, you may need blocks that span multiple columns to emphasize certain components or to represent larger entities. Mermaid allows for the adjustment of block widths to cover multiple columns, enhancing the diagram's readability and structure.

Example - Block Spanning Multiple Columns: To create a block diagram where one block spans across two columns, you can specify the desired width for each block:

In this example, the block labeled "A labels" spans one column, while blocks 'b', 'c' span 2 columns, and 'd' is again allocated its own column. This flexibility in block sizing is crucial for accurately representing systems with components of varying significance or size.

Composite blocks, or blocks within blocks, are an advanced feature in Mermaid's block diagram syntax. They allow for the representation of nested or hierarchical systems, where one component encompasses several subcomponents.

Example - Composite Blocks: Creating a composite block involves defining a parent block and then nesting other blocks within it. Here's how to define a composite block with nested elements:

In this syntax, 'D' is a nested block within a larger parent block. This feature is particularly useful for depicting complex structures, such as a server with multiple services or a department within a larger organizational framework.

Mermaid also allows for dynamic adjustment of column widths based on the content of the blocks. The width of the columns is determined by the widest block in the column, ensuring that the diagram remains balanced and readable.

Example - Dynamic Column Widths: In diagrams with varying block sizes, Mermaid automatically adjusts the column widths to fit the largest block in each column. Here's an example:

This example demonstrates how Mermaid dynamically adjusts the width of the columns to accommodate the widest block, in this case, 'a' and the composite block 'e'. This dynamic adjustment is essential for creating visually balanced and easy-to-understand diagrams.

Merging Blocks Horizontally: In scenarios where you need to stack blocks horizontally, you can use column width to accomplish the task. Blocks can be arranged vertically by putting them in a single column. Here is how you can create a block diagram in which 4 blocks are stacked on top of each other:

In this example, the width of the merged block dynamically adjusts to the width of the largest child block.

With these advanced configuration options, Mermaid's block diagrams can be tailored to represent a wide array of complex systems and structures. The flexibility offered by these features enables users to create diagrams that are both informative and visually appealing. In the following sections, we will explore further capabilities, including different block shapes and linking options.

Mermaid's block diagrams are not limited to standard rectangular shapes. A variety of block shapes are available, allowing for a more nuanced and tailored representation of different types of information or entities. This section outlines the different block shapes you can use in Mermaid and their specific applications.

Mermaid supports a range of block shapes to suit different diagramming needs, from basic geometric shapes to more specialized forms.

To create a block with round edges, which can be used to represent a softer or more flexible component:

A stadium-shaped block, resembling an elongated circle, can be used for components that are process-oriented:

For representing subroutines or contained processes, a block with double vertical lines is useful:

The cylindrical shape is ideal for representing databases or storage components:

A circle can be used for centralized or pivotal components:

For decision points, use a rhombus, and for unique or specialized processes, asymmetric and hexagon shapes can be utilized:

Parallelogram and trapezoid shapes are perfect for inputs/outputs and transitional processes:

For highlighting critical or high-priority components, a double circle can be effective:

Mermaid also offers unique shapes like block arrows and space blocks for directional flow and spacing.

Block arrows can visually indicate direction or flow within a process:

Space blocks can be used to create intentional empty spaces in the diagram, which is useful for layout and readability:

Note that you can set how many columns the space block occupied using the number notation space:num where num is a number indicating the num columns width. You can also use space which defaults to one column.

The variety of shapes and special blocks in Mermaid enhances the expressive power of block diagrams, allowing for more accurate and context-specific representations. These options give users the flexibility to create diagrams that are both informative and visually appealing. In the next sections, we will explore the ways to connect these blocks and customize their appearance.

Discuss the various shapes available for blocks, including standard shapes and special forms like block arrows and space blocks.

One of the key features of block diagrams in Mermaid is the ability to connect blocks using various types of edges or links. This section explores the different ways blocks can be interconnected to represent relationships and flows between components.

The most fundamental aspect of connecting blocks is the use of arrows or links. These connectors depict the relationships or the flow of information between the blocks. Mermaid offers a range of arrow types to suit different diagramming needs.

Example - Basic Links

A simple link with an arrow can be created to show direction or flow from one block to another:

This example illustrates a direct connection from block 'A' to block 'B', using a straightforward arrow.

This syntax creates a line connecting 'A' and 'B', implying a relationship or connection without indicating a specific direction.

In addition to connecting blocks, it's often necessary to describe or label the relationship. Mermaid allows for the inclusion of text on links, providing context to the connections.

Example - Text with Links To add text to a link, the syntax includes the text within the link definition:

This example show how to add descriptive text to the links, enhancing the information conveyed by the diagram.

Example - Edges and Styles:

Beyond the structure and layout of block diagrams, Mermaid offers extensive styling options. These customization features allow for the creation of more visually distinctive and informative diagrams. This section covers how to apply individual styles to blocks and how to use classes for consistent styling across multiple elements.

Mermaid enables detailed styling of individual blocks, allowing you to apply various CSS properties such as color, stroke, and border thickness. This feature is especially useful for highlighting specific parts of a diagram or for adhering to certain visual themes.

To apply custom styles to a block, you can use the style keyword followed by the block identifier and the desired CSS properties:

Mermaid enables applying styling to classes, which could make styling easier if you want to apply a certain set of styles to multiple elements, as you could just link those elements to a class.

In this example, a class named 'blue' is defined and applied to block 'A', while block 'B' receives individual styling. This demonstrates the flexibility of Mermaid in applying both shared and unique styles within the same diagram.

The ability to style blocks individually or through classes provides a powerful tool for enhancing the visual impact and clarity of block diagrams. Whether emphasizing certain elements or maintaining a cohesive design across the diagram, these styling capabilities are central to effective diagramming. The next sections will present practical examples and use cases, followed by tips for troubleshooting common issues.

The versatility of Mermaid's block diagrams becomes evident when applied to real-world scenarios. This section provides practical examples demonstrating the application of various features discussed in previous sections. These examples showcase how block diagrams can be used to represent complex systems and processes in an accessible and informative manner.

Combining the elements of structure, linking, and styling, we can create comprehensive diagrams that serve specific purposes in different contexts.

Illustrating a simple software system architecture with interconnected components:

This example shows a basic architecture with a frontend, backend, and database. The blocks are styled to differentiate between types of components.

Representing a business process flow with decision points and multiple stages:

These practical examples and scenarios underscore the utility of Mermaid block diagrams in simplifying and effectively communicating complex information across various domains.

The next section, 'Troubleshooting and Common Issues', will provide insights into resolving common challenges encountered when working with Mermaid block diagrams, ensuring a smooth diagramming experience.

Working with Mermaid block diagrams can sometimes present challenges, especially as the complexity of the diagrams increases. This section aims to provide guidance on resolving common issues and offers tips for managing more intricate diagram structures.

Understanding and avoiding common syntax errors is key to a smooth experience with Mermaid diagrams.

A common mistake is incorrect linking syntax, which can lead to unexpected results or broken diagrams:

Correction: Ensure that links between blocks are correctly specified with arrows (--> or ---) to define the direction and type of connection. Also remember that one of the fundamentals for block diagram is to give the author full control of where the boxes are positioned so in the example you need to add a space between the boxes:

Applying styles in the wrong context or with incorrect syntax can lead to blocks not being styled as intended:

Correction: Correct the syntax by ensuring proper separation of style properties with commas and using the correct CSS property format:

Managing complexity in Mermaid diagrams involves planning and employing best practices.

Break down complex diagrams into smaller, more manageable components. This approach not only makes the diagram easier to understand but also simplifies the creation and maintenance process.

Use classes to maintain consistent styling across similar elements. This not only saves time but also ensures a cohesive and professional appearance.

Use comments with %% within the Mermaid syntax to document the purpose of various parts of the diagram. This practice is invaluable for maintaining clarity, especially when working in teams or returning to a diagram after some time.

With these troubleshooting tips and best practices, you can effectively manage and resolve common issues in Mermaid block diagrams. The final section, 'Conclusion', will summarize the key points covered in this documentation and invite user feedback for continuous improvement.

**Examples:**

Example 1 (unknown):
```unknown
block
  A - B
```

---

## C4 Diagrams ​

**URL:** https://mermaid.js.org/syntax/c4.html

**Contents:**
- C4 Diagrams ​
      - Code:
- C4 System Context Diagram (C4Context) ​
      - Code:
- C4 Container diagram (C4Container) ​
      - Code:
- C4 Component diagram (C4Component) ​
      - Code:
- C4 Dynamic diagram (C4Dynamic) ​
      - Code:

C4 Diagram: This is an experimental diagram for now. The syntax and properties can change in future releases. Proper documentation will be provided when the syntax is stable.

Mermaid's C4 diagram syntax is compatible with plantUML. See example below:

For an example, see the source code demos/index.html

5 types of C4 charts are supported.

Please refer to the linked document C4-PlantUML syntax for how to write the C4 diagram.

C4 diagram is fixed style, such as css color, so different css is not provided under different skins. updateElementStyle and UpdateElementStyle are written in the diagram last part. updateElementStyle is inconsistent with the original definition and updates the style of the relationship, including the offset of the text label relative to the original position.

The layout does not use a fully automated layout algorithm. The position of shapes is adjusted by changing the order in which statements are written. So there is no plan to support the following Layout statements. The number of shapes per row and the number of boundaries can be adjusted using UpdateLayoutConfig.

The following unfinished features are not supported in the short term.

[x] Container diagram

[x] Component diagram

[x] Deployment diagram

[x] Relationship Types

[ ] Custom tags/stereotypes support and skin param updates

There are two ways to assign parameters with question marks. One uses the non-named parameter assignment method in the order of the parameters, and the other uses the named parameter assignment method, where the name must start with a $ symbol.

Example: UpdateRelStyle(from, to, ?textColor, ?lineColor, ?offsetX, ?offsetY)

**Examples:**

Example 1 (php):
```php
UpdateRelStyle(customerA, bankA, "red", "blue", "-40", "60")
UpdateRelStyle(customerA, bankA, $offsetX="-40", $offsetY="60", $lineColor="blue", $textColor="red")
UpdateRelStyle(customerA, bankA, $offsetY="60")
```

---

## Class diagrams ​

**URL:** https://mermaid.js.org/syntax/classDiagram.html

**Contents:**
- Class diagrams ​
      - Code:
- Syntax ​
  - Class ​
      - Code:
- Define a class ​
      - Code:
  - Class labels ​
      - Code:
      - Code:

"In software engineering, a class diagram in the Unified Modeling Language (UML) is a type of static structure diagram that describes the structure of a system by showing the system's classes, their attributes, operations (or methods), and the relationships among objects."

The class diagram is the main building block of object-oriented modeling. It is used for general conceptual modeling of the structure of the application, and for detailed modeling to translate the models into programming code. Class diagrams can also be used for data modeling. The classes in a class diagram represent both the main elements, interactions in the application, and the classes to be programmed.

Mermaid can render class diagrams.

UML provides mechanisms to represent class members, such as attributes and methods, and additional information about them. A single instance of a class in the diagram contains three compartments:

There are two ways to define a class:

Naming convention: a class name should be composed only of alphanumeric characters (including unicode), underscores, and dashes (-).

In case you need to provide a label for a class, you can use the following syntax:

You can also use backticks to escape special characters in the label:

UML provides mechanisms to represent class members such as attributes and methods, as well as additional information about them.

Mermaid distinguishes between attributes and functions/methods based on if the parenthesis () are present or not. The ones with () are treated as functions/methods, and all others as attributes.

There are two ways to define the members of a class, and regardless of whichever syntax is used to define the members, the output will still be same. The two different ways are :

Optionally you can end a method/function definition with the data type that will be returned (note: there must be a space between the final ) and the return type). An example:

Generics can be represented as part of a class definition, and for class members/return types. In order to denote an item as generic, you enclose that type within ~ (tilde). Nested type declarations such as List<List<int>> are supported, though generics that include a comma are currently not supported. (such as List<List<K, V>>)

note when a generic is used within a class definition, the generic type is NOT considered part of the class name. i.e.: for any syntax which required you to reference the class name, you need to drop the type part of the definition. This also means that mermaid does not currently support having two classes with the same name, but different generic types.

To describe the visibility (or encapsulation) of an attribute or method/function that is a part of a class (i.e. a class member), optional notation may be placed before that members' name:

note you can also include additional classifiers to a method definition by adding the following notation to the end of the method, i.e.: after the () or after the return type:

note you can also include additional classifiers to a field definition by adding the following notation to the very end:

A relationship is a general term covering the specific types of logical connections found on class and object diagrams.

There are eight different types of relations defined for classes under UML which are currently supported:

We can use the labels to describe the nature of the relation between two classes. Also, arrowheads can be used in the opposite direction as well:

It is possible to add label text to a relation:

Relations can logically represent an N:M association:

Where Relation Type can be one of:

And Link can be one of:

Classes can also be given a special relation type that defines a lollipop interface on the class. A lollipop interface is defined using the following syntax:

The interface (bar) with the lollipop connects to the class (foo).

Note: Each interface that is defined is unique and is meant to not be shared between classes / have multiple edges connecting to it.

A namespace groups classes.

Multiplicity or cardinality in class diagrams indicates the number of instances of one class that can be linked to an instance of the other class. For example, each company will have one or more employees (not zero), and each employee currently works for zero or one companies.

Multiplicity notations are placed near the end of an association.

The different cardinality options are :

Cardinality can be easily defined by placing the text option within quotes " before or after a given arrow. For example:

It is possible to annotate classes with markers to provide additional metadata about the class. This can give a clearer indication about its nature. Some common annotations include:

Annotations are defined within the opening << and closing >>. There are two ways to add an annotation to a class, and either way the output will be same:

Tip: In Mermaid class diagrams, annotations like <<interface>> can be attached in two ways:

Inline with the class definition (Recommended for consistency):

Separate line after the class definition:

Both methods are fully supported and produce identical diagrams. However, it is recommended to use the inline style for better readability and consistent formatting across diagrams.

Comments can be entered within a class diagram, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text until the next newline will be treated as a comment, including any class diagram syntax.

With class diagrams you can use the direction statement to set the direction in which the diagram will render:

It is possible to bind a click event to a node. The click can lead to either a javascript callback or to a link which will be opened in a new browser tab. Note: This functionality is disabled when using securityLevel='strict' and enabled when using securityLevel='loose'.

You would define these actions on a separate line after all classes have been declared.

It is possible to add notes on the diagram using note "line1\nline2". A note can be added for a specific class using note for <CLASS NAME> "line1\nline2".

Success The tooltip functionality and the ability to link to urls are available from version 0.5.2.

Beginner's tip—a full example using interactive links in an HTML page:

It is possible to apply specific styles such as a thicker border or a different background color to an individual node using the style keyword.

Note that notes and namespaces cannot be styled individually but do support themes.

More convenient than defining the style every time is to define a class of styles and attach this class to the nodes that should have a different look.

A class definition looks like the example below:

Also, it is possible to define style to multiple classes in one statement:

Attachment of a class to a node is done as per below:

It is also possible to attach a class to a list of nodes in one statement:

A shorter form of adding a class is to attach the classname to the node using the ::: operator:

If a class is named default it will be applied to all nodes. Specific styles and classes should be defined afterwards to override the applied default styling.

It is also possible to predefine classes in CSS styles that can be applied from the graph definition as in the example below:

cssClasses cannot be added using this shorthand method at the same time as a relation statement.

It is possible to hide the empty members box of a class node.

This is done by changing the hideEmptyMembersBox value of the class diagram configuration. For more information on how to edit the Mermaid configuration see the configuration page.

**Examples:**

Example 1 (json):
```json
[classA][Arrow][ClassB]
```

Example 2 (json):
```json
[classA][Arrow][ClassB]:LabelText
```

Example 3 (json):
```json
[Relation Type][Link][Relation Type]
```

Example 4 (json):
```json
[classA] "cardinality1" [Arrow] "cardinality2" [ClassB]:LabelText
```

---

## Diagram Syntax ​

**URL:** https://mermaid.js.org/intro/syntax-reference.html

**Contents:**
- Diagram Syntax ​
- Syntax Structure ​
      - Code:
- Diagram Breaking ​
- Mermaid Live Editor ​
- Configuration ​
  - Configuration Section in the Live Editor. ​
  - The initialize() call ​
  - Frontmatter for diagram code ​
      - Code:

Mermaid's syntax is used to create diagrams. You'll find that it is not too tricky and can be learned in a day. The next sections dive deep into the syntax of each diagram type.

Syntax, together with Deployment and Configuration constitute the whole of Mermaid.

Diagram Examples can be found in the Mermaid Live Editor, it is also a great practice area.

One would notice that all Diagrams definitions begin with a declaration of the diagram type, followed by the definitions of the diagram and its contents. This declaration notifies the parser which kind of diagram the code is supposed to generate. The only exception to this a Frontmatter configuration.

Line comments can ignore anything on the line after '%% '.

Unknown words and misspellings will break a diagram, while parameters silently fail.

Example : The code below is for an Entity Relationship Diagram, specified by the erDiagram declaration. What follows is the definition of the different Entities represented in it.

The Getting Started section can also provide some practical examples of mermaid syntax.

One should beware the use of some words or symbols that can break diagrams. These words or symbols are few and often only affect specific types of diagrams. The table below will continuously be updated.

Now, that you've seen what you should not add to your diagrams, you can play around with them in the Mermaid Live Editor.

Configuration is the third part of Mermaid, after deployment and syntax. It deals with the different ways that Mermaid can be customized across different deployments.

If you are interested in altering and customizing your Mermaid Diagrams, you will find the methods and values available for Configuration here. It includes themes. This section will introduce the different methods of configuring the behaviors and appearances of Mermaid Diagrams. The following are the most commonly used methods, and they are all tied to Mermaid Deployment methods.

Here you can edit certain values to change the behavior and appearance of the diagram.

Each of these techniques are functionally equivalent, but better for different deployments.

Used when Mermaid is called via an API, or through a <script> tag.

Frontmatter is the term for adding YAML metadata at the start of code. This allows for reconfiguration of a diagram before it is rendered. You can pass metadata Frontmatter with your definition by adding --- to the lines before and after the definition. This 'triple dash' MUST be the only character on the first line.

Frontmatter uses YAML syntax. It requires any indentation to be consistent and settings are case sensitive. Mermaid will silently ignore misspelling, but badly formed parameters will break the diagram.

Allows for the limited reconfiguration of a diagram just before it is rendered. It can alter the font style, color and other aesthetic aspects of the diagram. You can pass a directive alongside your definition inside %%{ }%%. It can be done either above or below your diagram definition.

An application of using Directives to change Themes. Theme is a value within Mermaid's configuration that dictates the color scheme for diagrams.

We've restructured how Mermaid renders diagrams, enabling new features like selecting layout and look. Currently, this is supported for flowcharts and state diagrams, with plans to extend support to all diagram types.

Mermaid offers a variety of styles or “looks” for your diagrams, allowing you to tailor the visual appearance to match your specific needs or preferences. Whether you prefer a hand-drawn or classic style, you can easily customize your diagrams.

How to Select a Look:

You can select a look by adding the look parameter in the metadata section of your Mermaid diagram code. Here’s an example:

In addition to customizing the look of your diagrams, Mermaid Chart now allows you to choose different layout algorithms to better organize and present your diagrams, especially when dealing with more complex structures. The layout algorithm dictates how nodes and edges are arranged on the page.

You can specify the layout algorithm directly in the metadata section of your Mermaid diagram code. Here’s an example:

In this example, the layout: elk line configures the diagram to use the ELK layout algorithm, along with the hand drawn look and forest theme.

When using the ELK layout, you can further refine the diagram’s configuration, such as how nodes are placed and whether parallel edges should be combined:

Example configuration:

These options give you the flexibility to create diagrams that not only look great but are also arranged to best suit your data’s structure and flow.

When integrating Mermaid, you can include look and layout configuration with the initialize call. This is also where you add the loading of elk.

**Examples:**

Example 1 (yaml):
```yaml
---
config:
  layout: elk
  elk:
    mergeEdges: true
    nodePlacementStrategy: LINEAR_SEGMENTS
---
flowchart LR
  A[Start] --> B{Choose Path}
  B -->|Option 1| C[Path 1]
  B -->|Option 2| D[Path 2]
```

Example 2 (yaml):
```yaml
---
config:
  layout: dagre
  look: classic
  theme: default
---

flowchart LR
A[Start] --> B{Choose Path}
B -->|Option 1| C[Path 1]
B -->|Option 2| D[Path 2]
```

---

## Entity Relationship Diagrams ​

**URL:** https://mermaid.js.org/syntax/entityRelationshipDiagram.html

**Contents:**
- Entity Relationship Diagrams ​
      - Code:
      - Code:
- Syntax ​
  - Entities and Relationships ​
    - Unicode text ​
      - Code:
    - Markdown formatting ​
      - Code:
  - Relationship Syntax ​

An entity–relationship model (or ER model) describes interrelated things of interest in a specific domain of knowledge. A basic ER model is composed of entity types (which classify the things of interest) and specifies relationships that can exist between entities (instances of those entity types) Wikipedia.

Note that practitioners of ER modelling almost always refer to entity types simply as entities. For example the CUSTOMER entity type would be referred to simply as the CUSTOMER entity. This is so common it would be inadvisable to do anything else, but technically an entity is an abstract instance of an entity type, and this is what an ER diagram shows - abstract instances, and the relationships between them. This is why entities are always named using singular nouns.

Mermaid can render ER diagrams

Entity names are often capitalised, although there is no accepted standard on this, and it is not required in Mermaid.

Relationships between entities are represented by lines with end markers representing cardinality. Mermaid uses the most popular crow's foot notation. The crow's foot intuitively conveys the possibility of many instances of the entity that it connects to.

ER diagrams can be used for various purposes, ranging from abstract logical models devoid of any implementation details, through to physical models of relational database tables. It can be useful to include attribute definitions on ER diagrams to aid comprehension of the purpose and meaning of entities. These do not necessarily need to be exhaustive; often a small subset of attributes is enough. Mermaid allows them to be defined in terms of their type and name.

When including attributes on ER diagrams, you must decide whether to include foreign keys as attributes. This probably depends on how closely you are trying to represent relational table structures. If your diagram is a logical model which is not meant to imply a relational implementation, then it is better to leave these out because the associative relationships already convey the way that entities are associated. For example, a JSON data structure can implement a one-to-many relationship without the need for foreign key properties, using arrays. Similarly an object-oriented programming language may use pointers or references to collections. Even for models that are intended for relational implementation, you might decide that inclusion of foreign key attributes duplicates information already portrayed by the relationships, and does not add meaning to entities. Ultimately, it's your choice.

Mermaid syntax for ER diagrams is compatible with PlantUML, with an extension to label the relationship. Each statement consists of the following parts:

This statement can be read as a property contains one or more rooms, and a room is part of one and only one property. You can see that the label here is from the first entity's perspective: a property contains a room, but a room does not contain a property. When considered from the perspective of the second entity, the equivalent label is usually very easy to infer. (Some ER diagrams label relationships from both perspectives, but this is not supported here, and is usually superfluous).

Only the first-entity part of a statement is mandatory. This makes it possible to show an entity with no relationships, which can be useful during iterative construction of diagrams. If any other parts of a statement are specified, then all parts are mandatory.

Entity names, relationships, and attributes all support unicode text.

Markdown formatting and text is also supported.

The relationship part of each statement can be broken down into three sub-components:

Cardinality is a property that describes how many elements of another entity can be related to the entity in question. In the above example a PROPERTY can have one or more ROOM instances associated to it, whereas a ROOM can only be associated with one PROPERTY. In each cardinality marker there are two characters. The outermost character represents a maximum value, and the innermost character represents a minimum value. The table below summarises possible cardinalities.

Relationships may be classified as either identifying or non-identifying and these are rendered with either solid or dashed lines respectively. This is relevant when one of the entities in question cannot have independent existence without the other. For example a firm that insures people to drive cars might need to store data on NAMED-DRIVERs. In modelling this we might start out by observing that a CAR can be driven by many PERSON instances, and a PERSON can drive many CARs - both entities can exist without the other, so this is a non-identifying relationship that we might specify in Mermaid as: PERSON }|..|{ CAR : "driver". Note the two dots in the middle of the relationship that will result in a dashed line being drawn between the two entities. But when this many-to-many relationship is resolved into two one-to-many relationships, we observe that a NAMED-DRIVER cannot exist without both a PERSON and a CAR - the relationships become identifying and would be specified using hyphens, which translate to a solid line:

Attributes can be defined for entities by specifying the entity name followed by a block containing multiple type name pairs, where a block is delimited by an opening { and a closing }. The attributes are rendered inside the entity boxes. For example:

The type values must begin with an alphabetic character and may contain digits, hyphens, underscores, parentheses and square brackets. The name values follow a similar format to type, but may start with an asterisk as another option to indicate an attribute is a primary key. Other than that, there are no restrictions, and there is no implicit set of valid data types.

An alias can be added to an entity using square brackets. If provided, the alias will be showed in the diagram instead of the entity name. Alias names follow all of the same rules as entity names.

Attributes may also have a key or comment defined. Keys can be PK, FK or UK, for Primary Key, Foreign Key or Unique Key (markdown formatting and unicode is not supported for keys). To specify multiple key constraints on a single attribute, separate them with a comma (e.g., PK, FK). A comment is defined by double quotes at the end of an attribute. Comments themselves cannot have double-quote characters in them.

The direction statement declares the direction of the diagram.

This declares that the diagram is oriented from top to bottom (TB). This can be reversed to be oriented from bottom to top (BT).

This declares that the diagram is oriented from left to right (LR). This can be reversed to be oriented from right to left (RL).

Possible diagram orientations are:

It is possible to apply specific styles such as a thicker border or a different background color to a node.

It is also possible to attach styles to a list of nodes in one statement:

More convenient than defining the style every time is to define a class of styles and attach this class to the nodes that should have a different look.

A class definition looks like the example below:

It is also possible to define multiple classes in one statement:

Attachment of a class to a node is done as per below:

It is also possible to attach a class to a list of nodes in one statement:

Multiple classes can be attached at the same time as well:

A shorter form of adding a class is to attach the classname to the node using the :::operator as per below:

This form can be used when declaring relationships between entities:

Similar to the class statement, the shorthand syntax can also apply multiple classes at once:

If a class is named default it will be assigned to all classes without specific class definitions.

Note: Custom styles from style or other class statements take priority and will overwrite the default styles. (e.g. The default class gives nodes a background color of pink but the blue class will give that node a background color of blue if applied.)

The layout of the diagram is handled by render(). The default layout is dagre.

For larger or more-complex diagrams, you can alternatively apply the ELK (Eclipse Layout Kernel) layout using your YAML frontmatter's config. For more information, see Customizing ELK Layout.

Your Mermaid code should be similar to the following:

Note that the site needs to use mermaid version 9.4+ for this to work and have this featured enabled in the lazy-loading configuration.

**Examples:**

Example 1 (typescript):
```typescript
<first-entity> [<relationship> <second-entity> : <relationship-label>]
```

Example 2 (css):
```css
PROPERTY ||--|{ ROOM : contains
```

Example 3 (unknown):
```unknown
style nodeId1,nodeId2 styleList
```

Example 4 (json):
```json
classDef className fill:#f9f,stroke:#333,stroke-width:4px
```

---

## Examples ​

**URL:** https://mermaid.js.org/syntax/examples.html

**Contents:**
- Examples ​
- Basic Pie Chart ​
      - Code:
      - Code:
- Basic sequence diagram ​
      - Code:
- Basic flowchart ​
      - Code:
- Larger flowchart with some styling ​
      - Code:

This page contains a collection of examples of diagrams and charts that can be created through mermaid and its myriad applications.

If you wish to learn how to support mermaid on your webpage, read the Beginner's Guide.

If you wish to learn about mermaid's syntax, Read the Diagram Syntax section.

---

## Flowcharts - Basic Syntax ​

**URL:** https://mermaid.js.org/syntax/flowchart.html?id=special-characters-that-break-syntax

**Contents:**
- Flowcharts - Basic Syntax ​
  - A node (default) ​
      - Code:
  - A node with text ​
      - Code:
    - Unicode text ​
      - Code:
    - Markdown formatting ​
      - Code:
  - Direction ​

Flowcharts are composed of nodes (geometric shapes) and edges (arrows or lines). The Mermaid code defines how nodes and edges are made and accommodates different arrow types, multi-directional arrows, and any linking to and from subgraphs.

If you are using the word "end" in a Flowchart node, capitalize the entire word or any of the letters (e.g., "End" or "END"), or apply this workaround. Typing "end" in all lowercase letters will break the Flowchart.

If you are using the letter "o" or "x" as the first letter in a connecting Flowchart node, add a space before the letter or capitalize the letter (e.g., "dev--- ops", "dev---Ops").

Typing "A---oB" will create a circle edge.

Typing "A---xB" will create a cross edge.

The id is what is displayed in the box.

Instead of flowchart one can also use graph.

It is also possible to set text in the box that differs from the id. If this is done several times, it is the last text found for the node that will be used. Also if you define edges for the node later on, you can omit text definitions. The one previously defined will be used when rendering the box.

Use " to enclose the unicode text.

Use double quotes and backticks "` text `" to enclose the markdown text.

This statement declares the direction of the Flowchart.

This declares the flowchart is oriented from top to bottom (TD or TB).

This declares the flowchart is oriented from left to right (LR).

Possible FlowChart orientations are:

Currently only the shape above is possible and not its mirror. This might change with future releases.

Mermaid introduces 30 new shapes to enhance the flexibility and precision of flowchart creation. These new shapes provide more options to represent processes, decisions, events, data storage visually, and other elements within your flowcharts, improving clarity and semantic meaning.

New Syntax for Shape Definition

Mermaid now supports a general syntax for defining shape types to accommodate the growing number of shapes. This syntax allows you to assign specific shapes to nodes using a clear and flexible format:

This syntax creates a node A as a rectangle. It renders in the same way as A["A"], or A.

Below is a comprehensive list of the newly introduced shapes and their corresponding semantic meanings, short names, and aliases:

Here’s an example flowchart that utilizes some of the newly introduced shapes:

Mermaid also introduces 2 special shapes to enhance your flowcharts: icon and image. These shapes allow you to include icons and images directly within your flowcharts, providing more visual context and clarity.

You can use the icon shape to include an icon in your flowchart. To use icons, you need to register the icon pack first. Follow the instructions to add custom icons. The syntax for defining an icon shape is as follows:

You can use the image shape to include an image in your flowchart. The syntax for defining an image shape is as follows:

If you want to resize an image, but keep the same aspect ratio, set h, and set constraint: on to constrain the aspect ratio. E.g.

Nodes can be connected with links/edges. It is possible to have different types of links or attach a text string to a link.

This can be a useful tool in some instances where you want to alter the default positioning of a node.

It is possible declare many links in the same line as per below:

It is also possible to declare multiple nodes links in the same line as per below:

You can then describe dependencies in a very expressive way. Like the one-liner below:

If you describe the same diagram using the basic syntax, it will take four lines. A word of warning, one could go overboard with this making the flowchart harder to read in markdown form. The Swedish word lagom comes to mind. It means, not too much and not too little. This goes for expressive syntaxes as well.

Mermaid now supports assigning IDs to edges, similar to how IDs and metadata can be attached to nodes. This feature lays the groundwork for more advanced styling, classes, and animation capabilities on edges.

To give an edge an ID, prepend the edge syntax with the ID followed by an @ character. For example:

In this example, e1 is the ID of the edge connecting A to B. You can then use this ID in later definitions or style statements, just like with nodes.

Once you have assigned an ID to an edge, you can turn on animations for that edge by defining the edge’s properties:

This tells Mermaid that the edge e1 should be animated.

In the initial version, two animation speeds are supported: fast and slow. Selecting a specific animation type is a shorthand for enabling animation and setting the animation speed in one go.

This is equivalent to { animate: true, animation: fast }.

You can also animate edges by assigning a class to them and then defining animation properties in a classDef statement. For example:

Note on Escaping Commas: When setting the stroke-dasharray property, remember to escape commas as \, since commas are used as delimiters in Mermaid’s style definitions.

There are new types of arrows supported:

There is the possibility to use multidirectional arrows.

Each node in the flowchart is ultimately assigned to a rank in the rendered graph, i.e. to a vertical or horizontal level (depending on the flowchart orientation), based on the nodes to which it is linked. By default, links can span any number of ranks, but you can ask for any link to be longer than the others by adding extra dashes in the link definition.

In the following example, two extra dashes are added in the link from node B to node E, so that it spans two more ranks than regular links:

Note Links may still be made longer than the requested number of ranks by the rendering engine to accommodate other requests.

When the link label is written in the middle of the link, the extra dashes must be added on the right side of the link. The following example is equivalent to the previous one:

For dotted or thick links, the characters to add are equals signs or dots, as summed up in the following table:

It is possible to put text within quotes in order to render more troublesome characters. As in the example below:

It is possible to escape characters using the syntax exemplified here.

Numbers given are base 10, so # can be encoded as #35;. It is also supported to use HTML character names.

You can also set an explicit id for the subgraph.

With the graphtype flowchart it is also possible to set edges to and from subgraphs as in the flowchart below.

With the graphtype flowcharts you can use the direction statement to set the direction which the subgraph will render like in this example.

If any of a subgraph's nodes are linked to the outside, subgraph direction will be ignored. Instead the subgraph will inherit the direction of the parent graph:

The "Markdown Strings" feature enhances flowcharts and mind maps by offering a more versatile string type, which supports text formatting options such as bold and italics, and automatically wraps text within labels.

This feature is applicable to node labels, edge labels, and subgraph labels.

The auto wrapping can be disabled by using

It is possible to bind a click event to a node, the click can lead to either a javascript callback or to a link which will be opened in a new browser tab.

This functionality is disabled when using securityLevel='strict' and enabled when using securityLevel='loose'.

Examples of tooltip usage below:

The tooltip text is surrounded in double quotes. The styles of the tooltip are set by the class .mermaidTooltip.

Success The tooltip functionality and the ability to link to urls are available from version 0.5.2.

?> Due to limitations with how Docsify handles JavaScript callback functions, an alternate working demo for the above code can be viewed at this jsfiddle.

Links are opened in the same browser tab/window by default. It is possible to change this by adding a link target to the click definition (_self, _blank, _parent and _top are supported):

Beginner's tip—a full example using interactive links in a html context:

Comments can be entered within a flow diagram, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any flow syntax

It is possible to style links. For instance, you might want to style a link that is going backwards in the flow. As links have no ids in the same way as nodes, some other way of deciding what style the links should be attached to is required. Instead of ids, the order number of when the link was defined in the graph is used, or use default to apply to all links. In the example below the style defined in the linkStyle statement will belong to the fourth link in the graph:

It is also possible to add style to multiple links in a single statement, by separating link numbers with commas:

It is possible to style the type of curve used for lines between items, if the default method does not meet your needs. Available curve styles include basis, bumpX, bumpY, cardinal, catmullRom, linear, monotoneX, monotoneY, natural, step, stepAfter, and stepBefore.

For a full list of available curves, including an explanation of custom curves, refer to the Shapes documentation in the d3-shape project.

Line styling can be achieved in two ways:

In this example, a left-to-right graph uses the stepBefore curve style:

You can assign IDs to edges. After assigning an ID you can modify the line style by modifying the edge's curve property using the following syntax:

It is possible to apply specific styles such as a thicker border or a different background color to a node.

More convenient than defining the style every time is to define a class of styles and attach this class to the nodes that should have a different look.

A class definition looks like the example below:

Also, it is possible to define style to multiple classes in one statement:

Attachment of a class to a node is done as per below:

It is also possible to attach a class to a list of nodes in one statement:

A shorter form of adding a class is to attach the classname to the node using the :::operator as per below:

This form can be used when declaring multiple links between nodes:

It is also possible to predefine classes in CSS styles that can be applied from the graph definition as in the example below:

If a class is named default it will be assigned to all classes without specific class definitions.

It is possible to add icons from fontawesome.

The icons are accessed via the syntax fa:#icon class name#.

There are two ways to display these FontAwesome icons:

You can register your own FontAwesome icon pack following the "Registering icon packs" instructions.

Supported prefixes: fa, fab, fas, far, fal, fad.

Note that it will fall back to FontAwesome CSS if FontAwesome packs are not registered.

Mermaid supports Font Awesome if the CSS is included on the website. Mermaid does not have any restriction on the version of Font Awesome that can be used.

Please refer the Official Font Awesome Documentation on how to include it in your website.

Adding this snippet in the <head> would add support for Font Awesome v6.5.1

It is possible to use custom icons served from Font Awesome as long as the website imports the corresponding kit.

Note that this is currently a paid feature from Font Awesome.

For custom icons, you need to use the fak prefix.

And trying to render it

In graph declarations, the statements also can now end without a semicolon. After release 0.2.16, ending a graph statement with semicolon is just optional. So the below graph declaration is also valid along with the old declarations of the graph.

A single space is allowed between vertices and the link. However there should not be any space between a vertex and its text and a link and its text. The old syntax of graph declaration will also work and hence this new feature is optional and is introduced to improve readability.

Below is the new declaration of the graph edges which is also valid along with the old declaration of the graph edges.

The layout of the diagram is done with the renderer. The default renderer is dagre.

Starting with Mermaid version 9.4, you can use an alternate renderer named elk. The elk renderer is better for larger and/or more complex diagrams.

The elk renderer is an experimental feature. You can change the renderer to elk by adding this directive:

Note that the site needs to use mermaid version 9.4+ for this to work and have this featured enabled in the lazy-loading configuration.

It is possible to adjust the width of the rendered flowchart.

This is done by defining mermaid.flowchartConfig or by the CLI to use a JSON file with the configuration. How to use the CLI is described in the mermaidCLI page. mermaid.flowchartConfig can be set to a JSON string with config parameters or the corresponding object.

**Examples:**

Example 1 (css):
```css
A@{ shape: rect }
```

Example 2 (css):
```css
flowchart TD
    A@{ img: "https://example.com/image.png", label: "Image Label", pos: "t", w: 60, h: 60, constraint: "off" }
```

Example 3 (julia):
```julia
subgraph title
    graph definition
end
```

Example 4 (yaml):
```yaml
---
config:
  markdownAutoWrap: false
---
graph LR
```

---

## Flowcharts - Basic Syntax ​

**URL:** https://mermaid.js.org/syntax/flowchart.html?id=flowcharts-basic-syntax

**Contents:**
- Flowcharts - Basic Syntax ​
  - A node (default) ​
      - Code:
  - A node with text ​
      - Code:
    - Unicode text ​
      - Code:
    - Markdown formatting ​
      - Code:
  - Direction ​

Flowcharts are composed of nodes (geometric shapes) and edges (arrows or lines). The Mermaid code defines how nodes and edges are made and accommodates different arrow types, multi-directional arrows, and any linking to and from subgraphs.

If you are using the word "end" in a Flowchart node, capitalize the entire word or any of the letters (e.g., "End" or "END"), or apply this workaround. Typing "end" in all lowercase letters will break the Flowchart.

If you are using the letter "o" or "x" as the first letter in a connecting Flowchart node, add a space before the letter or capitalize the letter (e.g., "dev--- ops", "dev---Ops").

Typing "A---oB" will create a circle edge.

Typing "A---xB" will create a cross edge.

The id is what is displayed in the box.

Instead of flowchart one can also use graph.

It is also possible to set text in the box that differs from the id. If this is done several times, it is the last text found for the node that will be used. Also if you define edges for the node later on, you can omit text definitions. The one previously defined will be used when rendering the box.

Use " to enclose the unicode text.

Use double quotes and backticks "` text `" to enclose the markdown text.

This statement declares the direction of the Flowchart.

This declares the flowchart is oriented from top to bottom (TD or TB).

This declares the flowchart is oriented from left to right (LR).

Possible FlowChart orientations are:

Currently only the shape above is possible and not its mirror. This might change with future releases.

Mermaid introduces 30 new shapes to enhance the flexibility and precision of flowchart creation. These new shapes provide more options to represent processes, decisions, events, data storage visually, and other elements within your flowcharts, improving clarity and semantic meaning.

New Syntax for Shape Definition

Mermaid now supports a general syntax for defining shape types to accommodate the growing number of shapes. This syntax allows you to assign specific shapes to nodes using a clear and flexible format:

This syntax creates a node A as a rectangle. It renders in the same way as A["A"], or A.

Below is a comprehensive list of the newly introduced shapes and their corresponding semantic meanings, short names, and aliases:

Here’s an example flowchart that utilizes some of the newly introduced shapes:

Mermaid also introduces 2 special shapes to enhance your flowcharts: icon and image. These shapes allow you to include icons and images directly within your flowcharts, providing more visual context and clarity.

You can use the icon shape to include an icon in your flowchart. To use icons, you need to register the icon pack first. Follow the instructions to add custom icons. The syntax for defining an icon shape is as follows:

You can use the image shape to include an image in your flowchart. The syntax for defining an image shape is as follows:

If you want to resize an image, but keep the same aspect ratio, set h, and set constraint: on to constrain the aspect ratio. E.g.

Nodes can be connected with links/edges. It is possible to have different types of links or attach a text string to a link.

This can be a useful tool in some instances where you want to alter the default positioning of a node.

It is possible declare many links in the same line as per below:

It is also possible to declare multiple nodes links in the same line as per below:

You can then describe dependencies in a very expressive way. Like the one-liner below:

If you describe the same diagram using the basic syntax, it will take four lines. A word of warning, one could go overboard with this making the flowchart harder to read in markdown form. The Swedish word lagom comes to mind. It means, not too much and not too little. This goes for expressive syntaxes as well.

Mermaid now supports assigning IDs to edges, similar to how IDs and metadata can be attached to nodes. This feature lays the groundwork for more advanced styling, classes, and animation capabilities on edges.

To give an edge an ID, prepend the edge syntax with the ID followed by an @ character. For example:

In this example, e1 is the ID of the edge connecting A to B. You can then use this ID in later definitions or style statements, just like with nodes.

Once you have assigned an ID to an edge, you can turn on animations for that edge by defining the edge’s properties:

This tells Mermaid that the edge e1 should be animated.

In the initial version, two animation speeds are supported: fast and slow. Selecting a specific animation type is a shorthand for enabling animation and setting the animation speed in one go.

This is equivalent to { animate: true, animation: fast }.

You can also animate edges by assigning a class to them and then defining animation properties in a classDef statement. For example:

Note on Escaping Commas: When setting the stroke-dasharray property, remember to escape commas as \, since commas are used as delimiters in Mermaid’s style definitions.

There are new types of arrows supported:

There is the possibility to use multidirectional arrows.

Each node in the flowchart is ultimately assigned to a rank in the rendered graph, i.e. to a vertical or horizontal level (depending on the flowchart orientation), based on the nodes to which it is linked. By default, links can span any number of ranks, but you can ask for any link to be longer than the others by adding extra dashes in the link definition.

In the following example, two extra dashes are added in the link from node B to node E, so that it spans two more ranks than regular links:

Note Links may still be made longer than the requested number of ranks by the rendering engine to accommodate other requests.

When the link label is written in the middle of the link, the extra dashes must be added on the right side of the link. The following example is equivalent to the previous one:

For dotted or thick links, the characters to add are equals signs or dots, as summed up in the following table:

It is possible to put text within quotes in order to render more troublesome characters. As in the example below:

It is possible to escape characters using the syntax exemplified here.

Numbers given are base 10, so # can be encoded as #35;. It is also supported to use HTML character names.

You can also set an explicit id for the subgraph.

With the graphtype flowchart it is also possible to set edges to and from subgraphs as in the flowchart below.

With the graphtype flowcharts you can use the direction statement to set the direction which the subgraph will render like in this example.

If any of a subgraph's nodes are linked to the outside, subgraph direction will be ignored. Instead the subgraph will inherit the direction of the parent graph:

The "Markdown Strings" feature enhances flowcharts and mind maps by offering a more versatile string type, which supports text formatting options such as bold and italics, and automatically wraps text within labels.

This feature is applicable to node labels, edge labels, and subgraph labels.

The auto wrapping can be disabled by using

It is possible to bind a click event to a node, the click can lead to either a javascript callback or to a link which will be opened in a new browser tab.

This functionality is disabled when using securityLevel='strict' and enabled when using securityLevel='loose'.

Examples of tooltip usage below:

The tooltip text is surrounded in double quotes. The styles of the tooltip are set by the class .mermaidTooltip.

Success The tooltip functionality and the ability to link to urls are available from version 0.5.2.

?> Due to limitations with how Docsify handles JavaScript callback functions, an alternate working demo for the above code can be viewed at this jsfiddle.

Links are opened in the same browser tab/window by default. It is possible to change this by adding a link target to the click definition (_self, _blank, _parent and _top are supported):

Beginner's tip—a full example using interactive links in a html context:

Comments can be entered within a flow diagram, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any flow syntax

It is possible to style links. For instance, you might want to style a link that is going backwards in the flow. As links have no ids in the same way as nodes, some other way of deciding what style the links should be attached to is required. Instead of ids, the order number of when the link was defined in the graph is used, or use default to apply to all links. In the example below the style defined in the linkStyle statement will belong to the fourth link in the graph:

It is also possible to add style to multiple links in a single statement, by separating link numbers with commas:

It is possible to style the type of curve used for lines between items, if the default method does not meet your needs. Available curve styles include basis, bumpX, bumpY, cardinal, catmullRom, linear, monotoneX, monotoneY, natural, step, stepAfter, and stepBefore.

For a full list of available curves, including an explanation of custom curves, refer to the Shapes documentation in the d3-shape project.

Line styling can be achieved in two ways:

In this example, a left-to-right graph uses the stepBefore curve style:

You can assign IDs to edges. After assigning an ID you can modify the line style by modifying the edge's curve property using the following syntax:

It is possible to apply specific styles such as a thicker border or a different background color to a node.

More convenient than defining the style every time is to define a class of styles and attach this class to the nodes that should have a different look.

A class definition looks like the example below:

Also, it is possible to define style to multiple classes in one statement:

Attachment of a class to a node is done as per below:

It is also possible to attach a class to a list of nodes in one statement:

A shorter form of adding a class is to attach the classname to the node using the :::operator as per below:

This form can be used when declaring multiple links between nodes:

It is also possible to predefine classes in CSS styles that can be applied from the graph definition as in the example below:

If a class is named default it will be assigned to all classes without specific class definitions.

It is possible to add icons from fontawesome.

The icons are accessed via the syntax fa:#icon class name#.

There are two ways to display these FontAwesome icons:

You can register your own FontAwesome icon pack following the "Registering icon packs" instructions.

Supported prefixes: fa, fab, fas, far, fal, fad.

Note that it will fall back to FontAwesome CSS if FontAwesome packs are not registered.

Mermaid supports Font Awesome if the CSS is included on the website. Mermaid does not have any restriction on the version of Font Awesome that can be used.

Please refer the Official Font Awesome Documentation on how to include it in your website.

Adding this snippet in the <head> would add support for Font Awesome v6.5.1

It is possible to use custom icons served from Font Awesome as long as the website imports the corresponding kit.

Note that this is currently a paid feature from Font Awesome.

For custom icons, you need to use the fak prefix.

And trying to render it

In graph declarations, the statements also can now end without a semicolon. After release 0.2.16, ending a graph statement with semicolon is just optional. So the below graph declaration is also valid along with the old declarations of the graph.

A single space is allowed between vertices and the link. However there should not be any space between a vertex and its text and a link and its text. The old syntax of graph declaration will also work and hence this new feature is optional and is introduced to improve readability.

Below is the new declaration of the graph edges which is also valid along with the old declaration of the graph edges.

The layout of the diagram is done with the renderer. The default renderer is dagre.

Starting with Mermaid version 9.4, you can use an alternate renderer named elk. The elk renderer is better for larger and/or more complex diagrams.

The elk renderer is an experimental feature. You can change the renderer to elk by adding this directive:

Note that the site needs to use mermaid version 9.4+ for this to work and have this featured enabled in the lazy-loading configuration.

It is possible to adjust the width of the rendered flowchart.

This is done by defining mermaid.flowchartConfig or by the CLI to use a JSON file with the configuration. How to use the CLI is described in the mermaidCLI page. mermaid.flowchartConfig can be set to a JSON string with config parameters or the corresponding object.

**Examples:**

Example 1 (css):
```css
A@{ shape: rect }
```

Example 2 (css):
```css
flowchart TD
    A@{ img: "https://example.com/image.png", label: "Image Label", pos: "t", w: 60, h: 60, constraint: "off" }
```

Example 3 (julia):
```julia
subgraph title
    graph definition
end
```

Example 4 (yaml):
```yaml
---
config:
  markdownAutoWrap: false
---
graph LR
```

---

## Flowcharts - Basic Syntax ​

**URL:** https://mermaid.js.org/syntax/flowchart.html

**Contents:**
- Flowcharts - Basic Syntax ​
  - A node (default) ​
      - Code:
  - A node with text ​
      - Code:
    - Unicode text ​
      - Code:
    - Markdown formatting ​
      - Code:
  - Direction ​

Flowcharts are composed of nodes (geometric shapes) and edges (arrows or lines). The Mermaid code defines how nodes and edges are made and accommodates different arrow types, multi-directional arrows, and any linking to and from subgraphs.

If you are using the word "end" in a Flowchart node, capitalize the entire word or any of the letters (e.g., "End" or "END"), or apply this workaround. Typing "end" in all lowercase letters will break the Flowchart.

If you are using the letter "o" or "x" as the first letter in a connecting Flowchart node, add a space before the letter or capitalize the letter (e.g., "dev--- ops", "dev---Ops").

Typing "A---oB" will create a circle edge.

Typing "A---xB" will create a cross edge.

The id is what is displayed in the box.

Instead of flowchart one can also use graph.

It is also possible to set text in the box that differs from the id. If this is done several times, it is the last text found for the node that will be used. Also if you define edges for the node later on, you can omit text definitions. The one previously defined will be used when rendering the box.

Use " to enclose the unicode text.

Use double quotes and backticks "` text `" to enclose the markdown text.

This statement declares the direction of the Flowchart.

This declares the flowchart is oriented from top to bottom (TD or TB).

This declares the flowchart is oriented from left to right (LR).

Possible FlowChart orientations are:

Currently only the shape above is possible and not its mirror. This might change with future releases.

Mermaid introduces 30 new shapes to enhance the flexibility and precision of flowchart creation. These new shapes provide more options to represent processes, decisions, events, data storage visually, and other elements within your flowcharts, improving clarity and semantic meaning.

New Syntax for Shape Definition

Mermaid now supports a general syntax for defining shape types to accommodate the growing number of shapes. This syntax allows you to assign specific shapes to nodes using a clear and flexible format:

This syntax creates a node A as a rectangle. It renders in the same way as A["A"], or A.

Below is a comprehensive list of the newly introduced shapes and their corresponding semantic meanings, short names, and aliases:

Here’s an example flowchart that utilizes some of the newly introduced shapes:

Mermaid also introduces 2 special shapes to enhance your flowcharts: icon and image. These shapes allow you to include icons and images directly within your flowcharts, providing more visual context and clarity.

You can use the icon shape to include an icon in your flowchart. To use icons, you need to register the icon pack first. Follow the instructions to add custom icons. The syntax for defining an icon shape is as follows:

You can use the image shape to include an image in your flowchart. The syntax for defining an image shape is as follows:

If you want to resize an image, but keep the same aspect ratio, set h, and set constraint: on to constrain the aspect ratio. E.g.

Nodes can be connected with links/edges. It is possible to have different types of links or attach a text string to a link.

This can be a useful tool in some instances where you want to alter the default positioning of a node.

It is possible declare many links in the same line as per below:

It is also possible to declare multiple nodes links in the same line as per below:

You can then describe dependencies in a very expressive way. Like the one-liner below:

If you describe the same diagram using the basic syntax, it will take four lines. A word of warning, one could go overboard with this making the flowchart harder to read in markdown form. The Swedish word lagom comes to mind. It means, not too much and not too little. This goes for expressive syntaxes as well.

Mermaid now supports assigning IDs to edges, similar to how IDs and metadata can be attached to nodes. This feature lays the groundwork for more advanced styling, classes, and animation capabilities on edges.

To give an edge an ID, prepend the edge syntax with the ID followed by an @ character. For example:

In this example, e1 is the ID of the edge connecting A to B. You can then use this ID in later definitions or style statements, just like with nodes.

Once you have assigned an ID to an edge, you can turn on animations for that edge by defining the edge’s properties:

This tells Mermaid that the edge e1 should be animated.

In the initial version, two animation speeds are supported: fast and slow. Selecting a specific animation type is a shorthand for enabling animation and setting the animation speed in one go.

This is equivalent to { animate: true, animation: fast }.

You can also animate edges by assigning a class to them and then defining animation properties in a classDef statement. For example:

Note on Escaping Commas: When setting the stroke-dasharray property, remember to escape commas as \, since commas are used as delimiters in Mermaid’s style definitions.

There are new types of arrows supported:

There is the possibility to use multidirectional arrows.

Each node in the flowchart is ultimately assigned to a rank in the rendered graph, i.e. to a vertical or horizontal level (depending on the flowchart orientation), based on the nodes to which it is linked. By default, links can span any number of ranks, but you can ask for any link to be longer than the others by adding extra dashes in the link definition.

In the following example, two extra dashes are added in the link from node B to node E, so that it spans two more ranks than regular links:

Note Links may still be made longer than the requested number of ranks by the rendering engine to accommodate other requests.

When the link label is written in the middle of the link, the extra dashes must be added on the right side of the link. The following example is equivalent to the previous one:

For dotted or thick links, the characters to add are equals signs or dots, as summed up in the following table:

It is possible to put text within quotes in order to render more troublesome characters. As in the example below:

It is possible to escape characters using the syntax exemplified here.

Numbers given are base 10, so # can be encoded as #35;. It is also supported to use HTML character names.

You can also set an explicit id for the subgraph.

With the graphtype flowchart it is also possible to set edges to and from subgraphs as in the flowchart below.

With the graphtype flowcharts you can use the direction statement to set the direction which the subgraph will render like in this example.

If any of a subgraph's nodes are linked to the outside, subgraph direction will be ignored. Instead the subgraph will inherit the direction of the parent graph:

The "Markdown Strings" feature enhances flowcharts and mind maps by offering a more versatile string type, which supports text formatting options such as bold and italics, and automatically wraps text within labels.

This feature is applicable to node labels, edge labels, and subgraph labels.

The auto wrapping can be disabled by using

It is possible to bind a click event to a node, the click can lead to either a javascript callback or to a link which will be opened in a new browser tab.

This functionality is disabled when using securityLevel='strict' and enabled when using securityLevel='loose'.

Examples of tooltip usage below:

The tooltip text is surrounded in double quotes. The styles of the tooltip are set by the class .mermaidTooltip.

Success The tooltip functionality and the ability to link to urls are available from version 0.5.2.

?> Due to limitations with how Docsify handles JavaScript callback functions, an alternate working demo for the above code can be viewed at this jsfiddle.

Links are opened in the same browser tab/window by default. It is possible to change this by adding a link target to the click definition (_self, _blank, _parent and _top are supported):

Beginner's tip—a full example using interactive links in a html context:

Comments can be entered within a flow diagram, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any flow syntax

It is possible to style links. For instance, you might want to style a link that is going backwards in the flow. As links have no ids in the same way as nodes, some other way of deciding what style the links should be attached to is required. Instead of ids, the order number of when the link was defined in the graph is used, or use default to apply to all links. In the example below the style defined in the linkStyle statement will belong to the fourth link in the graph:

It is also possible to add style to multiple links in a single statement, by separating link numbers with commas:

It is possible to style the type of curve used for lines between items, if the default method does not meet your needs. Available curve styles include basis, bumpX, bumpY, cardinal, catmullRom, linear, monotoneX, monotoneY, natural, step, stepAfter, and stepBefore.

For a full list of available curves, including an explanation of custom curves, refer to the Shapes documentation in the d3-shape project.

Line styling can be achieved in two ways:

In this example, a left-to-right graph uses the stepBefore curve style:

You can assign IDs to edges. After assigning an ID you can modify the line style by modifying the edge's curve property using the following syntax:

It is possible to apply specific styles such as a thicker border or a different background color to a node.

More convenient than defining the style every time is to define a class of styles and attach this class to the nodes that should have a different look.

A class definition looks like the example below:

Also, it is possible to define style to multiple classes in one statement:

Attachment of a class to a node is done as per below:

It is also possible to attach a class to a list of nodes in one statement:

A shorter form of adding a class is to attach the classname to the node using the :::operator as per below:

This form can be used when declaring multiple links between nodes:

It is also possible to predefine classes in CSS styles that can be applied from the graph definition as in the example below:

If a class is named default it will be assigned to all classes without specific class definitions.

It is possible to add icons from fontawesome.

The icons are accessed via the syntax fa:#icon class name#.

There are two ways to display these FontAwesome icons:

You can register your own FontAwesome icon pack following the "Registering icon packs" instructions.

Supported prefixes: fa, fab, fas, far, fal, fad.

Note that it will fall back to FontAwesome CSS if FontAwesome packs are not registered.

Mermaid supports Font Awesome if the CSS is included on the website. Mermaid does not have any restriction on the version of Font Awesome that can be used.

Please refer the Official Font Awesome Documentation on how to include it in your website.

Adding this snippet in the <head> would add support for Font Awesome v6.5.1

It is possible to use custom icons served from Font Awesome as long as the website imports the corresponding kit.

Note that this is currently a paid feature from Font Awesome.

For custom icons, you need to use the fak prefix.

And trying to render it

In graph declarations, the statements also can now end without a semicolon. After release 0.2.16, ending a graph statement with semicolon is just optional. So the below graph declaration is also valid along with the old declarations of the graph.

A single space is allowed between vertices and the link. However there should not be any space between a vertex and its text and a link and its text. The old syntax of graph declaration will also work and hence this new feature is optional and is introduced to improve readability.

Below is the new declaration of the graph edges which is also valid along with the old declaration of the graph edges.

The layout of the diagram is done with the renderer. The default renderer is dagre.

Starting with Mermaid version 9.4, you can use an alternate renderer named elk. The elk renderer is better for larger and/or more complex diagrams.

The elk renderer is an experimental feature. You can change the renderer to elk by adding this directive:

Note that the site needs to use mermaid version 9.4+ for this to work and have this featured enabled in the lazy-loading configuration.

It is possible to adjust the width of the rendered flowchart.

This is done by defining mermaid.flowchartConfig or by the CLI to use a JSON file with the configuration. How to use the CLI is described in the mermaidCLI page. mermaid.flowchartConfig can be set to a JSON string with config parameters or the corresponding object.

**Examples:**

Example 1 (css):
```css
A@{ shape: rect }
```

Example 2 (css):
```css
flowchart TD
    A@{ img: "https://example.com/image.png", label: "Image Label", pos: "t", w: 60, h: 60, constraint: "off" }
```

Example 3 (julia):
```julia
subgraph title
    graph definition
end
```

Example 4 (yaml):
```yaml
---
config:
  markdownAutoWrap: false
---
graph LR
```

---

## Gantt diagrams ​

**URL:** https://mermaid.js.org/syntax/gantt.html

**Contents:**
- Gantt diagrams ​
- A note to users ​
      - Code:
- Syntax ​
      - Code:
      - Code:
  - Title ​
  - Excludes ​
    - Weekend (v\11.0.0+) ​
      - Code:

A Gantt chart is a type of bar chart, first developed by Karol Adamiecki in 1896, and independently by Henry Gantt in the 1910s, that illustrates a project schedule and the amount of time it would take for any one project to finish. Gantt charts illustrate number of days between the start and finish dates of the terminal elements and summary elements of a project.

Gantt Charts will record each scheduled task as one continuous bar that extends from the left to the right. The x axis represents time and the y records the different tasks and the order in which they are to be completed.

It is important to remember that when a date, day, or collection of dates specific to a task are "excluded", the Gantt Chart will accommodate those changes by extending an equal number of days, towards the right, not by creating a gap inside the task. As shown here

However, if the excluded dates are between two tasks that are set to start consecutively, the excluded dates will be skipped graphically and left blank, and the following task will begin after the end of the excluded dates. As shown here

A Gantt chart is useful for tracking the amount of time it would take before a project is finished, but it can also be used to graphically represent "non-working days", with a few tweaks.

Mermaid can render Gantt diagrams as SVG, PNG or a MarkDown link that can be pasted into docs.

Tasks are by default sequential. A task start date defaults to the end date of the preceding task.

A colon, :, separates the task title from its metadata. Metadata items are separated by a comma, ,. Valid tags are active, done, crit, and milestone. Tags are optional, but if used, they must be specified first. After processing the tags, the remaining metadata items are interpreted as follows:

Support for keyword until was added in (v10.9.0+). This can be used to define a task which is running until some other specific task or milestone starts.

For simplicity, the table does not show the use of multiple tasks listed with the after keyword. Here is an example of how to use it and how it's interpreted:

The title is an optional string to be displayed at the top of the Gantt chart to describe the chart as a whole.

The excludes is an optional attribute that accepts specific dates in YYYY-MM-DD format, days of the week ("sunday") or "weekends", but not the word "weekdays". These date will be marked on the graph, and be excluded from the duration calculation of tasks. Meaning that if there are excluded dates during a task interval, the number of 'skipped' days will be added to the end of the task to ensure the duration is as specified in the code.

When excluding weekends, it is possible to configure the weekends to be either Friday and Saturday or Saturday and Sunday. By default weekends are Saturday and Sunday. To define the weekend start day, there is an optional attribute weekend that can be added in a new line followed by either friday or saturday.

You can divide the chart into various sections, for example to separate different parts of a project like development and documentation.

To do so, start a line with the section keyword and give it a name. (Note that unlike with the title for the entire chart, this name is required.

You can add milestones to the diagrams. Milestones differ from tasks as they represent a single instant in time and are identified by the keyword milestone. Below is an example on how to use milestones. As you may notice, the exact location of the milestone is determined by the initial date for the milestone and the "duration" of the task this way: initial date+duration/2.

The vert keyword lets you add vertical lines to your Gantt chart, making it easy to highlight important dates like deadlines, events, or checkpoints. These markers extend across the entire chart and are positioned based on the date you provide. Unlike milestones, vertical markers don’t take up a row. They’re purely visual reference points that help break up the timeline and make important moments easier to spot.

dateFormat defines the format of the date input of your gantt elements. How these dates are represented in the rendered chart output are defined by axisFormat.

The default input date format is YYYY-MM-DD. You can define your custom dateFormat.

The following formatting options are supported:

More info in: https://day.js.org/docs/en/parse/string-format/

The default output date format is YYYY-MM-DD. You can define your custom axisFormat, like 2020-Q1 for the first quarter of the year 2020.

The following formatting strings are supported:

More info in: https://github.com/d3/d3-time-format/tree/v4.0.0#locale_format

The default output ticks are auto. You can custom your tickInterval, like 1day or 1week.

More info in: https://github.com/d3/d3-time#interval_every

Week-based tickIntervals start the week on sunday by default. If you wish to specify another weekday on which the tickInterval should start, use the weekday option:

millisecond and second support was added in v10.3.0

The compact mode allows you to display multiple tasks in the same row. Compact mode can be enabled for a gantt chart by setting the display mode of the graph via preceding YAML settings.

Comments can be entered within a gantt chart, which will be ignored by the parser. Comments need to be on their own line and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any diagram syntax.

Styling of the Gantt diagram is done by defining a number of CSS classes. During rendering, these classes are extracted from the file located at src/diagrams/gantt/styles.js

You can style or hide the marker for the current date. To style it, add a value for the todayMarker key.

To hide the marker, set todayMarker to off.

It is possible to adjust the margins for rendering the gantt diagram.

This is done by defining the ganttConfig part of the configuration object. How to use the CLI is described in the mermaidCLI page.

mermaid.ganttConfig can be set to a JSON string with config parameters or the corresponding object.

It is possible to bind a click event to a task. The click can lead to either a javascript callback or to a link which will be opened in the current browser tab. Note: This functionality is disabled when using securityLevel='strict' and enabled when using securityLevel='loose'.

Beginner's tip—a full example using interactive links in an HTML context:

**Examples:**

Example 1 (unknown):
```unknown
dateFormat YYYY-MM-DD
```

Example 2 (unknown):
```unknown
axisFormat %Y-%m-%d
```

Example 3 (unknown):
```unknown
tickInterval 1day
```

Example 4 (unknown):
```unknown
/^([1-9][0-9]*)(millisecond|second|minute|hour|day|week|month)$/;
```

---

## GitGraph Diagrams ​

**URL:** https://mermaid.js.org/syntax/gitgraph.html

**Contents:**
- GitGraph Diagrams ​
      - Code:
- Syntax ​
      - Code:
  - Adding custom commit id ​
      - Code:
  - Modifying commit type ​
      - Code:
  - Adding Tags ​
      - Code:

A Git Graph is a pictorial representation of git commits and git actions(commands) on various branches.

These kind of diagram are particularly helpful to developers and devops teams to share their Git branching strategies. For example, it makes it easier to visualize how git flow works.

Mermaid can render Git diagrams

In Mermaid, we support the basic git operations like:

With the help of these key git commands, you will be able to draw a gitgraph in Mermaid very easily and quickly. Entity names are often capitalized, although there is no accepted standard on this, and it is not required in Mermaid.

NOTE: checkout and switch can be used interchangeably.

Mermaid syntax for a gitgraph is very straight-forward and simple. It follows a declarative-approach, where each commit is drawn on the timeline in the diagram, in order of its occurrences/presence in code. Basically, it follows the insertion order for each command.

First thing you do is to declare your diagram type using the gitgraph keyword. This gitgraph keyword, tells Mermaid that you wish to draw a gitgraph, and parse the diagram code accordingly.

Each gitgraph, is initialized with main branch. So unless you create a different branch, by-default the commits will go to the main branch. This is driven with how git works, where in the beginning you always start with the main branch (formerly called as master branch). And by-default, main branch is set as your current branch.

You make use of commit keyword to register a commit on the current branch. Let see how this works:

A simple gitgraph showing three commits on the default (main) branch:

If you look closely at the previous example, you can see the default branch main along with three commits. Also, notice that by default each commit has been given a unique & random ID. What if you wanted to give your own custom ID to a commit? Yes, it is possible to do that with Mermaid.

For a given commit you may specify a custom ID at the time of declaring it using the id attribute, followed by : and your custom value within a "" quote. For example: commit id: "your_custom_id"

Let us see how this works with the help of the following diagram:

In this example, we have given our custom IDs to the commits.

In Mermaid, a commit can be of three type, which render a bit different in the diagram. These types are:

For a given commit you may specify its type at the time of declaring it using the type attribute, followed by : and the required type option discussed above. For example: commit type: HIGHLIGHT

NOTE: If no commit type is specified, NORMAL is picked as default.

Let us see how these different commit type look with the help of the following diagram:

In this example, we have specified different types to each commit. Also, see how we have included both id and type together at the time of declaring our commits.

For a given commit you may decorate it as a tag, similar to the concept of tags or release version in git world. You can attach a custom tag at the time of declaring a commit using the tag attribute, followed by : and your custom value within "" quote. For example: commit tag: "your_custom_tag"

Let us see how this works with the help of the following diagram:

In this example, we have given custom tags to the commits. Also, see how we have combined all these attributes in a single commit declaration. You can mix-match these attributes as you like.

In Mermaid, in-order to create a new branch, you make use of the branch keyword. You also need to provide a name of the new branch. The name has to be unique and cannot be that of an existing branch. A branch name that could be confused for a keyword must be quoted within "". Usage examples: branch develop, branch "cherry-pick"

When Mermaid, reads the branch keyword, it creates a new branch and sets it as the current branch. Equivalent to you creating a new branch and checking it out in Git world.

Let see this in an example:

In this example, see how we started with default main branch, and pushed two commits on that. Then we created the develop branch, and all commits afterwards are put on the develop branch as it became the current branch.

In Mermaid, in order to switch to an existing branch, you make use of the checkout keyword. You also need to provide a name of an existing branch. If no branch is found with the given name, it will result in console error. Usage example: checkout develop

When Mermaid, reads the checkout keyword, it finds the given branch and sets it as the current branch. Equivalent to checking out a branch in the Git world.

Let see modify our previous example:

In this example, see how we started with default main branch, and pushed two commits on that. Then we created the develop branch, and all three commits afterwards are put on the develop branch as it became the current branch. After this we made use of the checkout keyword to set the current branch as main, and all commit that follow are registered against the current branch, i.e. main.

In Mermaid, in order to merge or join to an existing branch, you make use of the merge keyword. You also need to provide the name of an existing branch to merge from. If no branch is found with the given name, it will result in console error. Also, you can only merge two separate branches, and cannot merge a branch with itself. In such case an error is throw.

Usage example: merge develop

When Mermaid, reads the merge keyword, it finds the given branch and its head commit (the last commit on that branch), and joins it with the head commit on the current branch. Each merge results in a merge commit, represented in the diagram with filled double circle.

Let us modify our previous example to merge our two branches:

In this example, see how we started with default main branch, and pushed two commits on that. Then we created the develop branch, and all three commits afterwards are put on the develop branch as it became the current branch. After this we made use of the checkout keyword to set the current branch as main, and all commits that follow are registered against the current branch, i.e. main. After this we merge the develop branch onto the current branch main, resulting in a merge commit. Since the current branch at this point is still main, the last two commits are registered against that.

You can also decorate your merge with similar attributes as you did for the commit using:

And you can choose to use none, some or all of these attributes together. For example: merge develop id: "my_custom_id" tag: "my_custom_tag" type: REVERSE

Let us see how this works with the help of the following diagram:

Similar to how 'git' allows you to cherry-pick a commit from another branch onto the current branch, Mermaid also supports this functionality. You can also cherry-pick a commit from another branch using the cherry-pick keyword.

To use the cherry-pick keyword, you must specify the id using the id attribute, followed by : and your desired commit id within a "" quote. For example:

cherry-pick id: "your_custom_id"

Here, a new commit representing the cherry-pick is created on the current branch, and is visually highlighted in the diagram with a cherry and a tag depicting the commit id from which it is cherry-picked from.

A few important rules to note here are:

In Mermaid, you have the option to configure the gitgraph diagram. You can configure the following options:

Let's look at them one by one.

Sometimes you may want to hide the branch names and lines from the diagram. You can do this by using the showBranches keyword. By default its value is true. You can set it to false using directives.

Mermaid supports two types of commit labels layout. The default layout is rotated, which means the labels are placed below the commit circle, rotated at 45 degrees for better readability. This is particularly useful for commits with long labels.

The other option is horizontal, which means the labels are placed below the commit circle centred horizontally, and are not rotated. This is particularly useful for commits with short labels.

You can change the layout of the commit labels by using the rotateCommitLabel keyword in the directive. It defaults to true, which means the commit labels are rotated.

Usage example: Rotated commit labels

Usage example: Horizontal commit labels

Sometimes you may want to hide the commit labels from the diagram. You can do this by using the showCommitLabel keyword. By default its value is true. You can set it to false using directives.

Sometimes you may want to customize the name of the main/default branch. You can do this by using the mainBranchName keyword. By default its value is main. You can set it to any string using directives.

Look at the imaginary railroad map created using Mermaid. Here, we have changed the default main branch name to MetroLine1.

In Mermaid, by default the branches are shown in the order of their definition or appearance in the diagram code.

Sometimes you may want to customize the order of the branches. You can do this by using the order keyword next the branch definition. You can set it to a positive number.

Mermaid follows the given precedence order of the order keyword.

To fully control the order of all the branches, you must define order for all the branches.

Look at the diagram, all the branches are following the order defined.

Look at the diagram, here, all the branches without a specified order are drawn in their order of definition. Then, test4 branch is drawn because the order of 1. Then, main branch is drawn because the order of 2. And, lastly test1is drawn because the order of 3.

NOTE: Because we have overridden the mainBranchOrder to 2, the main branch is not drawn in the beginning, instead follows the ordering.

Here, we have changed the default main branch name to MetroLine1.

Mermaid supports three graph orientations: Left-to-Right (default), Top-to-Bottom, and Bottom-to-Top.

You can set this with either LR: (for Left-to-Right), TB: (for Top-to-Bottom) or BT: (for Bottom-to-Top) after gitGraph.

In Mermaid, the default orientation is for commits to run from left to right and for branches to be stacked on top of one another.

However, you can set this explicitly with LR: after gitGraph.

In TB (Top-to-Bottom) orientation, the commits run from top to bottom of the graph and branches are arranged side-by-side.

To orient the graph this way, you need to add TB: after gitGraph.

In BT (Bottom-to-Top) orientation, the commits run from bottom to top of the graph and branches are arranged side-by-side.

To orient the graph this way, you need to add BT: after gitGraph.

Commits in Mermaid display temporal information in gitgraph by default. For example if two commits are one commit away from its parent, the commit that was made earlier is rendered closer to its parent. You can turn this off by enabling the parallelCommits flag.

Mermaid supports a bunch of pre-defined themes which you can use to find the right one for you. PS: you can actually override an existing theme's variable to get your own custom theme going. Learn more about theming your diagram.

The following are the different pre-defined theme options:

NOTE: To change theme you can either use the initialize call or directives. Learn more about directives Let's put them to use, and see how our sample diagram looks in different themes:

Mermaid allows you to customize your diagram using theme variables which govern the look and feel of various elements of the diagram.

For understanding let us take a sample diagram with theme default, the default values of the theme variables is picked automatically from the theme. Later on we will see how to override the default values of the theme variables.

See how the default theme is used to set the colors for the branches:

Mermaid supports the theme variables to override the default values for up to 8 branches, i.e., you can set the color/styling of up to 8 branches using theme variables. After this threshold of 8 branches, the theme variables are reused in the cyclic manner, i.e. the 9th branch will use the color/styling of the 1st branch, or the branch at index position '8' will use the color/styling of the branch at index position '0'. More on this in the next section. See examples on Customizing branch label colors below

You can customize the branch colors using the git0 to git7 theme variables. Mermaid allows you to set the colors for up-to 8 branches, where git0 variable will drive the value of the first branch, git1 will drive the value of the second branch and so on.

NOTE: Default values for these theme variables are picked from the selected theme. If you want to override the default values, you can use the initialize call to add your custom theme variable values.

Now let's override the default values for the git0 to git3 variables:

See how the branch colors are changed to the values specified in the theme variables.

You can customize the branch label colors using the gitBranchLabel0 to gitBranchLabel7 theme variables. Mermaid allows you to set the colors for up-to 8 branches, where gitBranchLabel0 variable will drive the value of the first branch label, gitBranchLabel1 will drive the value of the second branch label and so on.

Lets see how the default theme is used to set the colors for the branch labels:

Now let's override the default values for the gitBranchLabel0 to gitBranchLabel2 variables:

Here, you can see that branch8 and branch9 colors and the styles are being picked from branch at index position 0 (main) and 1(branch1) respectively, i.e., branch themeVariables are repeated cyclically.

You can customize commit using the commitLabelColor and commitLabelBackground theme variables for changes in the commit label color and background color respectively.

Example: Now let's override the default values for the commitLabelColor to commitLabelBackground variables:

See how the commit label color and background color are changed to the values specified in the theme variables.

You can customize commit using the commitLabelFontSize theme variables for changing in the font size of the commit label .

Example: Now let's override the default values for the commitLabelFontSize variable:

See how the commit label font size changed.

You can customize commit using the tagLabelFontSize theme variables for changing in the font size of the tag label .

Example: Now let's override the default values for the tagLabelFontSize variable:

See how the tag label font size changed.

You can customize tag using the tagLabelColor,tagLabelBackground and tagLabelBorder theme variables for changes in the tag label color,tag label background color and tag label border respectively. Example: Now let's override the default values for the tagLabelColor, tagLabelBackground and to tagLabelBorder variables:

See how the tag colors are changed to the values specified in the theme variables.

You can customize the highlight commit colors in relation to the branch it is on using the gitInv0 to gitInv7 theme variables. Mermaid allows you to set the colors for up-to 8 branches specific highlight commit, where gitInv0 variable will drive the value of the first branch's highlight commits, gitInv1 will drive the value of the second branch's highlight commit label and so on.

Now let's override the default values for the git0 to git3 variables:

See how the highlighted commit color on the first branch is changed to the value specified in the theme variable gitInv0.

---

## Mermaid Kanban Diagram Documentation ​

**URL:** https://mermaid.js.org/syntax/kanban.html

**Contents:**
- Mermaid Kanban Diagram Documentation ​
- Overview ​
      - Code:
- Defining Columns ​
- Adding Tasks to Columns ​
- Adding Metadata to Tasks ​
- Supported Metadata Keys ​
      - Code:
- Configuration Options ​
- Full Example ​

Mermaid’s Kanban diagram allows you to create visual representations of tasks moving through different stages of a workflow. This guide explains how to use the Kanban diagram syntax, based on the provided example.

A Kanban diagram in Mermaid starts with the kanban keyword, followed by the definition of columns (stages) and tasks within those columns.

Columns represent the different stages in your workflow, such as “Todo,” “In Progress,” “Done,” etc. Each column is defined using a unique identifier and a title enclosed in square brackets.

Tasks are listed under their respective columns with an indentation. Each task also has a unique identifier and a description enclosed in square brackets.

You can include additional metadata for each task using the @{ ... } syntax. Metadata can contain key-value pairs like assigned, ticket, priority, etc. This will be rendered added to the rendering of the node.

You can customize the Kanban diagram using a configuration block at the beginning of your markdown file. This is useful for setting global settings like a base URL for tickets. Currently there is one configuration option for kanban diagrams ticketBaseUrl. This can be set as in the following example:

When the kanban item has an assigned ticket number the ticket number in the diagram will have a link to an external system where the ticket is defined. The ticketBaseUrl sets the base URL to the external system and #TICKET# is replaced with the ticket value from task metadata to create a valid link.

Below is the full Kanban diagram based on the provided example:

In conclusion, creating a Kanban diagram in Mermaid is a straightforward process that effectively visualizes your workflow. Start by using the kanban keyword to initiate the diagram. Define your columns with unique identifiers and titles to represent different stages of your project. Under each column, list your tasks—also with unique identifiers—and provide detailed descriptions as needed. Remember that proper indentation is crucial; tasks must be indented under their parent columns to maintain the correct structure.

You can enhance your diagram by adding optional metadata to tasks using the @{ ... } syntax, which allows you to include additional context such as assignee, ticket numbers, and priority levels. For further customization, utilize the configuration block at the top of your file to set global options like ticketBaseUrl for linking tickets directly from your diagram.

By adhering to these guidelines—ensuring unique identifiers, proper indentation, and utilizing metadata and configuration options—you can create a comprehensive and customized Kanban board that effectively maps out your project’s workflow using Mermaid.

**Examples:**

Example 1 (unknown):
```unknown
columnId[Column Title]
```

Example 2 (unknown):
```unknown
taskId[Task Description]
```

Example 3 (unknown):
```unknown
•	taskId: A unique identifier for the task.
•	[Task Description]: The description of the task.
```

Example 4 (unknown):
```unknown
docs[Create Documentation]
```

---

## Mindmap ​

**URL:** https://mermaid.js.org/syntax/mindmap.html

**Contents:**
- Mindmap ​
  - An example of a mindmap. ​
      - Code:
- Syntax ​
      - Code:
- Different shapes ​
  - Square ​
      - Code:
  - Rounded square ​
      - Code:

Mindmap: This is an experimental diagram for now. The syntax and properties can change in future releases. The syntax is stable except for the icon integration which is the experimental part.

"A mind map is a diagram used to visually organize information into a hierarchy, showing relationships among pieces of the whole. It is often created around a single concept, drawn as an image in the center of a blank page, to which associated representations of ideas such as images, words and parts of words are added. Major ideas are connected directly to the central concept, and other ideas branch out from those major ideas." Wikipedia

The syntax for creating Mindmaps is simple and relies on indentation for setting the levels in the hierarchy.

In the following example you can see how there are 3 different levels. One with starting at the left of the text and another level with two rows starting at the same column, defining the node A. At the end there is one more level where the text is indented further than the previous lines defining the nodes B and C.

In summary is a simple text outline where there is one node at the root level called Root which has one child A. A in turn has two children Band C. In the diagram below we can see this rendered as a mindmap.

In this way we can use a text outline to generate a hierarchical mindmap.

Mermaid mindmaps can show nodes using different shapes. When specifying a shape for a node the syntax is similar to flowchart nodes, with an id followed by the shape definition and with the text within the shape delimiters. Where possible we try/will try to keep the same shapes as for flowcharts, even though they are not all supported from the start.

Mindmap can show the following shapes:

More shapes will be added, beginning with the shapes available in flowcharts.

As with flowcharts you can add icons to your nodes but with an updated syntax. The styling for the font based icons are added during the integration so that they are available for the web page. This is not something a diagram author can do but has to be done with the site administrator or the integrator. Once the icon fonts are in place you add them to the mind map nodes using the ::icon() syntax. You place the classes for the icon within the parenthesis like in the following example where icons for material design and Font Awesome 5 are displayed. The intention is that this approach should be used for all diagrams supporting icons. Experimental feature: This wider scope is also the reason Mindmaps are experimental as this syntax and approach could change.

Again the syntax for adding classes is similar to flowcharts. You can add classes using a triple colon following a number of css classes separated by space. In the following example one of the nodes has two custom classes attached urgent turning the background red and the text white and large increasing the font size:

These classes need to be supplied by the site administrator.

The actual indentation does not really matter only compared with the previous rows. If we take the previous example and disrupt it a little we can see how the calculations are performed. Let us start with placing C with a smaller indentation than B but larger then A.

This outline is unclear as B clearly is a child of A but when we move on to C the clarity is lost. C is neither a child of B with a higher indentation nor does it have the same indentation as B. The only thing that is clear is that the first node with smaller indentation, indicating a parent, is A. Then Mermaid relies on this known truth and compensates for the unclear indentation and selects A as a parent of C leading till the same diagram with B and C as siblings.

The "Markdown Strings" feature enhances mind maps by offering a more versatile string type, which supports text formatting options such as bold and italics, and automatically wraps text within labels.

Mindmap uses the experimental lazy loading & async rendering features which could change in the future. From version 9.4.0 this diagram is included in mermaid but use lazy loading in order to keep the size of mermaid down. This is important in order to be able to add additional diagrams going forward.

You can still use the pre 9.4.0 method to add mermaid with mindmaps to a web page:

From version 9.4.0 you can simplify this code to:

You can also refer the implementation in the live editor to see how the async loading is done.

Mermaid also supports a Tidy Tree layout for mindmaps.

Instructions to add and register tidy-tree layout are present in Tidy Tree Configuration

**Examples:**

Example 1 (unknown):
```unknown
mindmap
    Root
        A
            B
            C
```

Example 2 (unknown):
```unknown
mindmap
    Root
        A
            B
          C
```

Example 3 (python):
```python
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@9.3.0/dist/mermaid.esm.min.mjs';
  import mindmap from 'https://cdn.jsdelivr.net/npm/@mermaid-js/mermaid-mindmap@9.3.0/dist/mermaid-mindmap.esm.min.mjs';
  await mermaid.registerExternalDiagrams([mindmap]);
</script>
```

Example 4 (jsx):
```jsx
<script type="module">
  import mermaid from 'https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs';
</script>
```

---

## Packet Diagram (v11.0.0+) ​

**URL:** https://mermaid.js.org/syntax/packet.html

**Contents:**
- Packet Diagram (v11.0.0+) ​
- Introduction ​
- Usage ​
- Syntax ​
  - Bits Syntax (v11.7.0+) ​
- Examples ​
      - Code:
      - Code:
- Details of Syntax ​
- Configuration ​

A packet diagram is a visual representation used to illustrate the structure and contents of a network packet. Network packets are the fundamental units of data transferred over a network.

This diagram type is particularly useful for developers, network engineers, educators, and students who require a clear and concise way to represent the structure of network packets.

Using start and end bit counts can be difficult, especially when modifying a design. For this we add a bit count field, which starts from the end of the previous field automagically. Use +<count> to set the number of bits, thus:

Please refer to the configuration guide for details.

**Examples:**

Example 1 (yaml):
```yaml
packet
start: "Block name" %% Single-bit block
start-end: "Block name" %% Multi-bit blocks
... More Fields ...
```

Example 2 (julia):
```julia
packet
+1: "Block name" %% Single-bit block
+8: "Block name" %% 8-bit block
9-15: "Manually set start and end, it's fine to mix and match"
... More Fields ...
```

---

## Pie chart diagrams ​

**URL:** https://mermaid.js.org/syntax/pie.html

**Contents:**
- Pie chart diagrams ​
      - Code:
- Syntax ​
- Example ​
      - Code:
- Configuration ​

A pie chart (or a circle chart) is a circular statistical graphic, which is divided into slices to illustrate numerical proportion. In a pie chart, the arc length of each slice (and consequently its central angle and area), is proportional to the quantity it represents. While it is named for its resemblance to a pie which has been sliced, there are variations on the way it can be presented. The earliest known pie chart is generally credited to William Playfair's Statistical Breviary of 1801 -Wikipedia

Mermaid can render Pie Chart diagrams.

Drawing a pie chart is really simple in mermaid.

Pie chart values must be positive numbers greater than zero. Negative values are not allowed and will result in an error.

[pie] [showData] (OPTIONAL) [title] [titlevalue] (OPTIONAL) "[datakey1]" : [dataValue1] "[datakey2]" : [dataValue2] "[datakey3]" : [dataValue3] . .

Possible pie diagram configuration parameters:

---

## Quadrant Chart ​

**URL:** https://mermaid.js.org/syntax/quadrantChart.html

**Contents:**
- Quadrant Chart ​
- Example ​
      - Code:
- Syntax ​
  - Title ​
    - Example ​
  - x-axis ​
    - Example ​
  - y-axis ​
    - Example ​

A quadrant chart is a visual representation of data that is divided into four quadrants. It is used to plot data points on a two-dimensional grid, with one variable represented on the x-axis and another variable represented on the y-axis. The quadrants are determined by dividing the chart into four equal parts based on a set of criteria that is specific to the data being analyzed. Quadrant charts are often used to identify patterns and trends in data, and to prioritize actions based on the position of data points within the chart. They are commonly used in business, marketing, and risk management, among other fields.

If there are no points available in the chart both axis text and quadrant will be rendered in the center of the respective quadrant. If there are points x-axis labels will rendered from the left of the respective quadrant also they will be displayed at the bottom of the chart, and y-axis labels will be rendered at the bottom of the respective quadrant, the quadrant text will render at the top of the respective quadrant.

For points x and y value min value is 0 and max value is 1.

The title is a short description of the chart and it will always render on top of the chart.

The x-axis determines what text would be displayed in the x-axis. In x-axis there is two part left and right you can pass both or you can pass only left. The statement should start with x-axis then the left axis text followed by the delimiter --> then right axis text.

The y-axis determines what text would be displayed in the y-axis. In y-axis there is two part top and bottom you can pass both or you can pass only bottom. The statement should start with y-axis then the bottom axis text followed by the delimiter --> then top axis text.

The quadrant-[1,2,3,4] determine what text would be displayed inside the quadrants.

Points are used to plot a circle inside the quadrantChart. The syntax is <text>: [x, y] here x and y value is in the range 0 - 1.

Points can either be styled directly or with defined shared classes

**Examples:**

Example 1 (unknown):
```unknown
quadrantChart
    title This is a sample example
```

Example 2 (json):
```json
Point A: [0.9, 0.0] radius: 12
Point B: [0.8, 0.1] color: #ff3300, radius: 10
Point C: [0.7, 0.2] radius: 25, color: #00ff33, stroke-color: #10f0f0
Point D: [0.6, 0.3] radius: 15, stroke-color: #00ff0f, stroke-width: 5px ,color: #ff33f0
```

Example 3 (julia):
```julia
Point A:::class1: [0.9, 0.0]
Point B:::class2: [0.8, 0.1]
Point C:::class3: [0.7, 0.2]
Point D:::class3: [0.7, 0.2]
classDef class1 color: #109060
classDef class2 color: #908342, radius : 10, stroke-color: #310085, stroke-width: 10px
classDef class3 color: #f00fff, radius : 10
```

---

## Radar Diagram (v11.6.0+) ​

**URL:** https://mermaid.js.org/syntax/radar.html

**Contents:**
- Radar Diagram (v11.6.0+) ​
- Introduction ​
- Usage ​
- Syntax ​
- Examples ​
      - Code:
      - Code:
- Details of Syntax ​
  - Title ​
  - Axis ​

A radar diagram is a simple way to plot low-dimensional data in a circular format.

It is also known as a radar chart, spider chart, star chart, cobweb chart, polar chart, or Kiviat diagram.

This diagram type is particularly useful for developers, data scientists, and engineers who require a clear and concise way to represent data in a circular format.

It is commonly used to graphically summarize and compare the performance of multiple entities across multiple dimensions.

title: The title is an optional field that allows to render a title at the top of the radar diagram.

axis: The axis keyword is used to define the axes of the radar diagram.

Each axis is represented by an ID and an optional label.

Multiple axes can be defined in a single line.

curve: The curve keyword is used to define the data points for a curve in the radar diagram.

Each curve is represented by an ID, an optional label, and a list of values.

Values can be defined by a list of numbers or a list of key-value pairs. If key-value pairs are used, the key represents the axis ID and the value represents the data point. Else, the data points are assumed to be in the order of the axes defined.

Multiple curves can be defined in a single line.

Please refer to the configuration guide for details.

The default values for these variables depend on the theme used. To override the default values, set the desired values in the themeVariables section of the configuration:

config: themeVariables: cScale0: "#FF0000" cScale1: "#00FF00"

Radar charts support the color scales cScale${i} where i is a number from 0 to the theme's maximum number of colors in its color scale. Usually, the maximum number of colors is 12.

Specific variables for radar resides inside the radar key. To set the radar style options, use this syntax.

config: themeVariables: radar: axisColor: "#FF0000"

**Examples:**

Example 1 (unknown):
```unknown
radar-beta
axis A, B, C, D, E
curve c1{1,2,3,4,5}
curve c2{5,4,3,2,1}
... More Fields ...
```

Example 2 (unknown):
```unknown
radar-beta
  title Title of the Radar Diagram
  ...
```

Example 3 (unknown):
```unknown
radar-beta
  axis id1["Label1"]
  axis id2["Label2"], id3["Label3"]
  ...
```

Example 4 (css):
```css
radar-beta
  axis axis1, axis2, axis3
  curve id1["Label1"]{1, 2, 3}
  curve id2["Label2"]{4, 5, 6}, id3{7, 8, 9}
  curve id4{ axis3: 30, axis1: 20, axis2: 10 }
  ...
```

---

## Requirement Diagram ​

**URL:** https://mermaid.js.org/syntax/requirementDiagram.html

**Contents:**
- Requirement Diagram ​
      - Code:
- Syntax ​
  - Requirement ​
  - Element ​
  - Markdown Formatting ​
      - Code:
  - Relationship ​
- Larger Example ​
      - Code:

A Requirement diagram provides a visualization for requirements and their connections, to each other and other documented elements. The modeling specs follow those defined by SysML v1.6.

Rendering requirements is straightforward.

There are three types of components to a requirement diagram: requirement, element, and relationship.

The grammar for defining each is defined below. Words denoted in angle brackets, such as <word>, are enumerated keywords that have options elaborated in a table. user_defined_... is use in any place where user input is expected.

An important note on user text: all input can be surrounded in quotes or not. For example, both id: "here is an example" and id: here is an example are both valid. However, users must be careful with unquoted input. The parser will fail if another keyword is detected.

A requirement definition contains a requirement type, name, id, text, risk, and verification method. The syntax follows:

Type, risk, and method are enumerations defined in SysML.

An element definition contains an element name, type, and document reference. These three are all user defined. The element feature is intended to be lightweight but allow requirements to be connected to portions of other documents.

In places where user defined text is possible (like names, requirement text, element docref, etc.), you can:

Relationships are comprised of a source node, destination node, and relationship type.

Each follows the definition format of

"name of source" and "name of destination" should be names of requirement or element nodes defined elsewhere.

A relationship type can be one of contains, copies, derives, satisfies, verifies, refines, or traces.

Each relationship is labeled in the diagram.

This example uses all features of the diagram.

The diagram can be rendered in different directions using the direction statement. Valid values are:

Requirements and elements can be styled using direct styling or classes. As a rule of thumb, when applying styles or classes, it accepts a list of requirement or element names and a list of class names allowing multiple assignments at a time (The only exception is the shorthand syntax ::: which can assign multiple classes but only to one requirement or element at a time).

Use the style keyword to apply CSS styles directly:

Define reusable styles using classDef:

If a class is named default it will be applied to all nodes. Specific styles and classes should be defined afterwards to override the applied default styling.

Classes can be applied in two ways:

**Examples:**

Example 1 (css):
```css
<type> user_defined_name {
    id: user_defined_id
    text: user_defined text
    risk: <risk>
    verifymethod: <method>
}
```

Example 2 (css):
```css
element user_defined_name {
    type: user_defined_type
    docref: user_defined_ref
}
```

Example 3 (json):
```json
{name of source} - <type> -> {name of destination}
```

Example 4 (r):
```r
{name of destination} <- <type> - {name of source}
```

---

## Sankey diagram (v10.3.0+) ​

**URL:** https://mermaid.js.org/syntax/sankey.html

**Contents:**
- Sankey diagram (v10.3.0+) ​
- Example ​
      - Code:
- Syntax ​
  - Basic ​
      - Code:
  - Empty Lines ​
      - Code:
  - Commas ​
      - Code:

A sankey diagram is a visualization used to depict a flow from one set of values to another.

This is an experimental diagram. Its syntax are very close to plain CSV, but it is to be extended in the nearest future.

The things being connected are called nodes and the connections are called links.

This example taken from observable. It may be rendered a little bit differently, though, in terms of size and colors.

The idea behind syntax is that a user types sankey keyword first, then pastes raw CSV below and get the result.

It implements CSV standard as described here with subtle differences:

It is implied that 3 columns inside CSV should represent source, target and value accordingly:

CSV does not support empty lines without comma delimiters by default. But you can add them if needed:

If you need to have a comma, wrap it in double quotes:

If you need to have double quote, put a pair of them inside quoted string:

You can customize link colors, node alignments and diagram dimensions.

You can adjust links' color by setting linkColor to one of those:

Graph layout can be changed by setting nodeAlignment to:

**Examples:**

Example 1 (typescript):
```typescript
<script>
  const config = {
    startOnLoad: true,
    securityLevel: 'loose',
    sankey: {
      width: 800,
      height: 400,
      linkColor: 'source',
      nodeAlignment: 'left',
    },
  };
  mermaid.initialize(config);
</script>
```

---

## Sequence diagrams ​

**URL:** https://mermaid.js.org/syntax/sequenceDiagram.html

**Contents:**
- Sequence diagrams ​
      - Code:
- Syntax ​
  - Participants ​
      - Code:
  - Actors ​
      - Code:
  - Boundary ​
      - Code:
  - Control ​

A Sequence diagram is an interaction diagram that shows how processes operate with one another and in what order.

Mermaid can render sequence diagrams.

A note on nodes, the word "end" could potentially break the diagram, due to the way that the mermaid language is scripted.

If unavoidable, one must use parentheses(), quotation marks "", or brackets {},[], to enclose the word "end". i.e : (end), [end], {end}.

The participants can be defined implicitly as in the first example on this page. The participants or actors are rendered in order of appearance in the diagram source text. Sometimes you might want to show the participants in a different order than how they appear in the first message. It is possible to specify the actor's order of appearance by doing the following:

If you specifically want to use the actor symbol instead of a rectangle with text you can do so by using actor statements as per below.

If you want to use the boundary symbol for a participant, use the JSON configuration syntax as shown below.

If you want to use the control symbol for a participant, use the JSON configuration syntax as shown below.

If you want to use the entity symbol for a participant, use the JSON configuration syntax as shown below.

If you want to use the database symbol for a participant, use the JSON configuration syntax as shown below.

If you want to use the collections symbol for a participant, use the JSON configuration syntax as shown below.

If you want to use the queue symbol for a participant, use the JSON configuration syntax as shown below.

The actor can have a convenient identifier and a descriptive label.

It is possible to create and destroy actors by messages. To do so, add a create or destroy directive before the message.

Create directives support actor/participant distinction and aliases. The sender or the recipient of a message can be destroyed but only the recipient can be created.

If an error of the following type occurs when creating or deleting an actor/participant:

The destroyed participant participant-name does not have an associated destroying message after its declaration. Please check the sequence diagram.

And fixing diagram code does not get rid of this error and rendering of all other diagrams results in the same error, then you need to update the mermaid version to (v10.7.0+).

The actor(s) can be grouped in vertical boxes. You can define a color (if not, it will be transparent) and/or a descriptive label using the following notation:

If your group name is a color you can force the color to be transparent:

Messages can be of two displayed either solid or with a dotted line.

There are ten types of arrows currently supported:

It is possible to activate and deactivate an actor. (de)activation can be dedicated declarations:

There is also a shortcut notation by appending +/- suffix to the message arrow:

Activations can be stacked for same actor:

It is possible to add notes to a sequence diagram. This is done by the notation Note [ right of | left of | over ] [Actor]: Text in note content

See the example below:

It is also possible to create notes spanning two participants:

Line break can be added to Note and Message:

Line breaks in Actor names requires aliases:

It is possible to express loops in a sequence diagram. This is done by the notation

See the example below:

It is possible to express alternative paths in a sequence diagram. This is done by the notation

or if there is sequence that is optional (if without else).

See the example below:

It is possible to show actions that are happening in parallel.

This is done by the notation

See the example below:

It is also possible to nest parallel blocks.

It is possible to show actions that must happen automatically with conditional handling of circumstances.

This is done by the notation

See the example below:

It is also possible to have no options at all

This critical block can also be nested, equivalently to the par statement as seen above.

It is possible to indicate a stop of the sequence within the flow (usually used to model exceptions).

This is done by the notation

See the example below:

It is possible to highlight flows by providing colored background rects. This is done by the notation

The colors are defined using rgb and rgba syntax.

See the examples below:

Comments can be entered within a sequence diagram, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any diagram syntax

It is possible to escape characters using the syntax exemplified here.

Numbers given are base 10, so # can be encoded as #35;. It is also supported to use HTML character names.

Because semicolons can be used instead of line breaks to define the markup, you need to use #59; to include a semicolon in message text.

It is possible to get a sequence number attached to each arrow in a sequence diagram. This can be configured when adding mermaid to the website as shown below:

It can also be turned on via the diagram code as in the diagram:

Actors can have popup-menus containing individualized links to external pages. For example, if an actor represented a web service, useful links might include a link to the service health dashboard, repo containing the code for the service, or a wiki page describing the service.

This can be configured by adding one or more link lines with the format:

There is an advanced syntax that relies on JSON formatting. If you are comfortable with JSON format, then this exists as well.

This can be configured by adding the links lines with the format:

Styling of a sequence diagram is done by defining a number of css classes. During rendering these classes are extracted from the file located at src/themes/sequence.scss

It is possible to adjust the margins for rendering the sequence diagram.

This is done by defining mermaid.sequenceConfig or by the CLI to use a json file with the configuration. How to use the CLI is described in the mermaidCLI page. mermaid.sequenceConfig can be set to a JSON string with config parameters or the corresponding object.

**Examples:**

Example 1 (php):
```php
create participant B
A --> B: Hello
```

Example 2 (julia):
```julia
box Aqua Group Description
... actors ...
end
box Group without description
... actors ...
end
box rgb(33,66,99)
... actors ...
end
box rgba(33,66,99,0.5)
... actors ...
end
```

Example 3 (julia):
```julia
box transparent Aqua
... actors ...
end
```

Example 4 (json):
```json
[Actor][Arrow][Actor]:Message text
```

---

## State diagrams ​

**URL:** https://mermaid.js.org/syntax/stateDiagram.html

**Contents:**
- State diagrams ​
      - Code:
      - Code:
- States ​
      - Code:
      - Code:
      - Code:
- Transitions ​
      - Code:
      - Code:

"A state diagram is a type of diagram used in computer science and related fields to describe the behavior of systems. State diagrams require that the system described is composed of a finite number of states; sometimes, this is indeed the case, while at other times this is a reasonable abstraction." Wikipedia

Mermaid can render state diagrams. The syntax tries to be compliant with the syntax used in plantUml as this will make it easier for users to share diagrams between mermaid and plantUml.

In state diagrams systems are described in terms of states and how one state can change to another state via a transition. The example diagram above shows three states: Still, Moving and Crash. You start in the Still state. From Still you can change to the Moving state. From Moving you can change either back to the Still state or to the Crash state. There is no transition from Still to Crash. (You can't crash if you're still.)

A state can be declared in multiple ways. The simplest way is to define a state with just an id:

Another way is by using the state keyword with a description as per below:

Another way to define a state with a description is to define the state id followed by a colon and the description:

Transitions are path/edges when one state passes into another. This is represented using text arrow, "-->".

When you define a transition between two states and the states are not already defined, the undefined states are defined with the id from the transition. You can later add descriptions to states defined this way.

It is possible to add text to a transition to describe what it represents:

There are two special states indicating the start and stop of the diagram. These are written with the [*] syntax and the direction of the transition to it defines it either as a start or a stop state.

In a real world use of state diagrams you often end up with diagrams that are multidimensional as one state can have several internal states. These are called composite states in this terminology.

In order to define a composite state you need to use the state keyword followed by an id and the body of the composite state between {}. You can name a composite state on a separate line just like a simple state. See the example below:

You can do this in several layers:

You can also define transitions also between composite states:

You cannot define transitions between internal states belonging to different composite states

Sometimes you need to model a choice between two or more paths, you can do so using <<choice>>.

It is possible to specify a fork in the diagram using <<fork>> <<join>>.

Sometimes nothing says it better than a Post-it note. That is also the case in state diagrams.

Here you can choose to put the note to the right of or to the left of a node.

As in plantUml you can specify concurrency using the -- symbol.

With state diagrams you can use the direction statement to set the direction which the diagram will render like in this example.

Comments can be entered within a state diagram chart, which will be ignored by the parser. Comments need to be on their own line, and must be prefaced with %% (double percent signs). Any text after the start of the comment to the next newline will be treated as a comment, including any diagram syntax

As with other diagrams (like flowcharts), you can define a style in the diagram itself and apply that named style to a state or states in the diagram.

These are the current limitations with state diagram classDefs:

These are in development and will be available in a future version.

You define a style using the classDef keyword, which is short for "class definition" (where "class" means something like a CSS class) followed by a name for the style, and then one or more property-value pairs. Each property-value pair is a valid CSS property name followed by a colon (:) and then a value.

Here is an example of a classDef with just one property-value pair:

If you want to have more than one property-value pair then you put a comma (,) between each property-value pair.

Here is an example with three property-value pairs:

There are two ways to apply a classDef style to a state:

A class statement tells Mermaid to apply the named classDef to one or more classes. The form is:

Here is an example applying the badBadEvent style to a state named Crash:

Here is an example applying the movement style to the two states Moving and Crash:

Here is a diagram that shows the examples in use. Note that the Crash state has two classDef styles applied: movement and badBadEvent

You can apply a classDef style to a state using the ::: (three colons) operator. The syntax is

You can use this in a diagram within a statement using a class. This includes the start and end states. For example:

Spaces can be added to a state by first defining the state with an id and then referencing the id later.

In the following example there is a state with the id yswsii and description Your state with spaces in it. After it has been defined, yswsii is used in the diagram in the first transition ([*] --> yswsii) and also in the transition to YetAnotherState (yswsii --> YetAnotherState). (yswsii has been styled so that it is different from the other states.)

**Examples:**

Example 1 (unknown):
```unknown
classDef movement font-style:italic;
```

Example 2 (json):
```json
classDef badBadEvent fill:#f00,color:white,font-weight:bold,stroke-width:2px,stroke:yellow
```

Example 3 (unknown):
```unknown
class [one or more state names, separated by commas] [name of a style defined with classDef]
```

Example 4 (php):
```php
class Crash badBadEvent
```

---

## Timeline Diagram ​

**URL:** https://mermaid.js.org/syntax/timeline.html

**Contents:**
- Timeline Diagram ​
  - An example of a timeline ​
      - Code:
- Syntax ​
      - Code:
- Grouping of time periods in sections/ages ​
      - Code:
- Wrapping of text for long time-periods or events ​
      - Code:
      - Code:

Timeline: This is an experimental diagram for now. The syntax and properties can change in future releases. The syntax is stable except for the icon integration which is the experimental part.

"A timeline is a type of diagram used to illustrate a chronology of events, dates, or periods of time. It is usually presented graphically to indicate the passing of time, and it is usually organized chronologically. A basic timeline presents a list of events in chronological order, usually using dates as markers. A timeline can also be used to show the relationship between events, such as the relationship between the events of a person's life" (Wikipedia).

The syntax for creating Timeline diagram is simple. You always start with the timeline keyword to let mermaid know that you want to create a timeline diagram.

After that there is a possibility to add a title to the timeline. This is done by adding a line with the keyword title followed by the title text.

Then you add the timeline data, where you always start with a time period, followed by a colon and then the text for the event. Optionally you can add a second colon and then the text for the event. So, you can have one or more events per time period.

NOTE: Both time period and event are simple text, and not limited to numbers.

Let us look at the syntax for the example above.

In this way we can use a text outline to generate a timeline diagram. The sequence of time period and events is important, as it will be used to draw the timeline. The first time period will be placed at the left side of the timeline, and the last time period will be placed at the right side of the timeline.

Similarly, the first event will be placed at the top for that specific time period, and the last event will be placed at the bottom.

You can group time periods in sections/ages. This is done by adding a line with the keyword section followed by the section name.

All subsequent time periods will be placed in this section until a new section is defined.

If no section is defined, all time periods will be placed in the default section.

Let us look at an example, where we have grouped the time periods in sections.

As you can see, the time periods are placed in the sections, and the sections are placed in the order they are defined.

All time periods and events under a given section follow a similar color scheme. This is done to make it easier to see the relationship between time periods and events.

By default, the text for time-periods and events will be wrapped if it is too long. This is done to avoid that the text is drawn outside the diagram.

You can also use <br> to force a line break.

Let us look at another example, where we have a long time period, and a long event.

As explained earlier, each section has a color scheme, and each time period and event under a section follow the similar color scheme.

However, if there is no section defined, then we have two possibilities:

NOTE: that there are no sections defined, and each time period and its corresponding events will have its own color scheme.

You will need to add this option either via mermaid.initialize function or directives.

let us look at same example, where we have disabled the multiColor option.

You can customize the color scheme using the cScale0 to cScale11 theme variables, which will change the background colors. Mermaid allows you to set unique colors for up-to 12 sections, where cScale0 variable will drive the value of the first section or time-period, cScale1 will drive the value of the second section and so on. In case you have more than 12 sections, the color scheme will start to repeat.

If you also want to change the foreground color of a section, you can do so use theme variables corresponding cScaleLabel0 to cScaleLabel11 variables.

NOTE: Default values for these theme variables are picked from the selected theme. If you want to override the default values, you can use the initialize call to add your custom theme variable values.

Now let's override the default values for the cScale0 to cScale2 variables:

See how the colors are changed to the values specified in the theme variables.

Mermaid supports a bunch of pre-defined themes which you can use to find the right one for you. PS: you can actually override an existing theme's variable to get your own custom theme going. Learn more about theming your diagram.

The following are the different pre-defined theme options:

NOTE: To change theme you can either use the initialize call or directives. Learn more about directives Let's put them to use, and see how our sample diagram looks in different themes:

Timeline uses experimental lazy loading & async rendering features which could change in the future.The lazy loading is important in order to be able to add additional diagrams going forward.

You can use this method to add mermaid including the timeline diagram to a web page:

You can also refer the implementation in the live editor to see how the async loading is done.

**Examples:**

Example 1 (json):
```json
{time period} : {event}
```

Example 2 (json):
```json
{time period} : {event} : {event}
```

Example 3 (json):
```json
{time period} : {event}
              : {event}
              : {event}
```

Example 4 (css):
```css
mermaid.initialize({
        theme: 'base',
        startOnLoad: true,
        logLevel: 0,
        timeline: {
          disableMulticolor: false,
        },
        ...
        ...
```

---

## Treemap Diagram ​

**URL:** https://mermaid.js.org/syntax/treemap.html

**Contents:**
- Treemap Diagram ​
- Introduction ​
- Syntax ​
  - Node Definition ​
- Examples ​
  - Basic Treemap ​
      - Code:
  - Hierarchical Treemap ​
      - Code:
  - Treemap with Styling ​

A treemap diagram displays hierarchical data as a set of nested rectangles. Each branch of the tree is represented by a rectangle, which is then tiled with smaller rectangles representing sub-branches.

This is a new diagram type in Mermaid. Its syntax may evolve in future versions.

Treemap diagrams are an effective way to visualize hierarchical data and show proportions between categories and subcategories. The size of each rectangle is proportional to the value it represents, making it easy to compare different parts of a hierarchy.

Treemap diagrams are particularly useful for:

Nodes in a treemap are defined using the following syntax:

Treemap diagrams can be customized using Mermaid's styling and configuration options.

You can define custom styles for nodes using the classDef syntax, which is a standard feature across many Mermaid diagram types:

You can customize the colors of your treemap using the theme configuration:

You can adjust the padding around the treemap diagram using the diagramPadding configuration option:

The treemap diagram supports the following configuration options:

Values in treemap diagrams can be formatted to display in different ways using the valueFormat configuration option. This option primarily uses D3's format specifiers to control how numbers are displayed, with some additional special cases for common formats.

Some common format patterns:

The treemap diagram supports both standard D3 format specifiers and some common currency formats that combine the dollar sign with other formatting options.

Example with currency formatting:

Example with percentage formatting:

Treemap diagrams are commonly used for:

If treemap diagrams don't suit your needs, consider these alternatives:

The treemap diagram implementation in Mermaid is designed to be simple to use while providing powerful visualization capabilities. As this is a newer diagram type, feedback and feature requests are welcome through the Mermaid GitHub repository.

**Examples:**

Example 1 (json):
```json
treemap-beta
"Section 1"
    "Leaf 1.1": 12
    "Section 1.2"
      "Leaf 1.2.1": 12
"Section 2"
    "Leaf 2.1": 20
    "Leaf 2.2": 25
```

---

## User Journey Diagram ​

**URL:** https://mermaid.js.org/syntax/userJourney.html

**Contents:**
- User Journey Diagram ​
      - Code:

User journeys describe at a high level of detail exactly what steps different users take to complete a specific task within a system, application or website. This technique shows the current (as-is) user workflow, and reveals areas of improvement for the to-be workflow. (Wikipedia)

Mermaid can render user journey diagrams:

Each user journey is split into sections, these describe the part of the task the user is trying to complete.

Tasks syntax is Task name: <score>: <comma separated list of actors>

Score is a number between 1 and 5, inclusive.

---

## XY Chart ​

**URL:** https://mermaid.js.org/syntax/xyChart.html

**Contents:**
- XY Chart ​
- Example ​
      - Code:
- Syntax ​
  - Orientations ​
  - Title ​
    - Example ​
  - x-axis ​
    - Example ​
  - y-axis ​

In the context of mermaid-js, the XY chart is a comprehensive charting module that encompasses various types of charts that utilize both x-axis and y-axis for data representation. Presently, it includes two fundamental chart types: the bar chart and the line chart. These charts are designed to visually display and analyze data that involve two numerical variables.

It's important to note that while the current implementation of mermaid-js includes these two chart types, the framework is designed to be dynamic and adaptable. Therefore, it has the capacity for expansion and the inclusion of additional chart types in the future. This means that users can expect an evolving suite of charting options within the XY chart module, catering to various data visualization needs as new chart types are introduced over time.

All text values that contain only one word can be written without ". If a text value has many words in it, specifically if it contains spaces, enclose the value in "

The chart can be drawn horizontal or vertical, default value is vertical.

The title is a short description of the chart and it will always render on top of the chart.

If the title is a single word one no need to use ", but if it has space " is needed

The x-axis primarily serves as a categorical value, although it can also function as a numeric range value when needed.

The y-axis is employed to represent numerical range values, it cannot have categorical values.

Both x and y axis are optional if not provided we will try to create the range

A line chart offers the capability to graphically depict lines.

A bar chart offers the capability to graphically depict bars.

The only two things required are the chart name (xychart) and one data set. So you will be able to draw a chart with a simple config like

Themes for xychart reside inside the xychart attribute, allowing customization through the following syntax:

To set the color for lines and bars, use the plotColorPalette parameter. Colors in the palette will correspond sequentially to the elements in your chart (e.g., first bar/line will use the first color specified in the palette).

**Examples:**

Example 1 (unknown):
```unknown
xychart horizontal
...
```

Example 2 (unknown):
```unknown
xychart
    title "This is a simple example"
    ...
```

Example 3 (unknown):
```unknown
xychart
    line [+1.3, .6, 2.4, -.34]
```

Example 4 (yaml):
```yaml
---
config:
  themeVariables:
    xyChart:
      titleColor: '#ff0000'
---
```

---

## ZenUML ​

**URL:** https://mermaid.js.org/syntax/zenuml.html

**Contents:**
- ZenUML ​
      - Code:
- Syntax ​
  - Participants ​
      - Code:
  - Annotators ​
      - Code:
  - Aliases ​
      - Code:
- Messages ​

A Sequence diagram is an interaction diagram that shows how processes operate with one another and in what order.

Mermaid can render sequence diagrams with ZenUML. Note that ZenUML uses a different syntax than the original Sequence Diagram in mermaid.

The participants can be defined implicitly as in the first example on this page. The participants or actors are rendered in order of appearance in the diagram source text. Sometimes you might want to show the participants in a different order than how they appear in the first message. It is possible to specify the actor's order of appearance by doing the following:

If you specifically want to use symbols instead of just rectangles with text you can do so by using the annotator syntax to declare participants as per below.

Here are the available annotators:

The participants can have a convenient identifier and a descriptive label.

Messages can be one of:

You can think of a sync (blocking) method in a programming language.

You can think of an async (non-blocking) method in a programming language. Fire an event and forget about it.

We use new keyword to create an object.

There are three ways to express a reply message:

The third way @return is rarely used, but it is useful when you want to return to one level up.

Sync messages and Creation messages are naturally nestable with {}.

It is possible to add comments to a sequence diagram with // comment syntax. Comments will be rendered above the messages or fragments. Comments on other places are ignored. Markdown is supported.

See the example below:

It is possible to express loops in a ZenUML diagram. This is done by any of the following notations:

See the example below:

It is possible to express alternative paths in a sequence diagram. This is done by the notation

See the example below:

It is possible to render an opt fragment. This is done by the notation

See the example below:

It is possible to show actions that are happening in parallel.

This is done by the notation

See the example below:

It is possible to indicate a stop of the sequence within the flow (usually used to model exceptions).

This is done by the notation

See the example below:

Zenuml uses the experimental lazy loading & async rendering features which could change in the future.

You can use this method to add mermaid including the zenuml diagram to a web page:

**Examples:**

Example 1 (unknown):
```unknown
while(condition) {
    ...statements...
}
```

Example 2 (unknown):
```unknown
if(condition1) {
    ...statements...
} else if(condition2) {
    ...statements...
} else {
    ...statements...
}
```

Example 3 (unknown):
```unknown
opt {
  ...statements...
}
```

Example 4 (unknown):
```unknown
par {
  statement1
  statement2
  statement3
}
```

---
