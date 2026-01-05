---
name: mermaid
description: Mermaid diagram syntax and usage. Use when creating flowcharts, sequence diagrams, Gantt charts, class diagrams, state diagrams, ER diagrams, user journey diagrams, or any Mermaid-based diagrams
---

# Mermaid Skill

Mermaid diagram syntax and usage. use when creating flowcharts, sequence diagrams, gantt charts, class diagrams, state diagrams, er diagrams, user journey diagrams, or any mermaid-based diagrams, generated from official documentation.

## When to Use This Skill

This skill should be triggered when:
- Working with mermaid
- Asking about mermaid features or APIs
- Implementing mermaid solutions
- Debugging mermaid code
- Learning mermaid best practices

## Quick Reference

### Common Patterns

**Pattern 1:** Architecture Diagrams Documentation (v11.1.0+) ​In the context of mermaid-js, the architecture diagram is used to show the relationship between services and resources commonly found within the Cloud or CI/CD deployments. In an architecture diagram, services (nodes) are connected by edges. Related services can be placed within groups to better illustrate how they are organized.Example ​Code:mermaidCtrl + Enter|Run ▶Syntax ​The building blocks of an architecture are groups, services, edges, and junctions.For supporting components, icons are declared by surrounding the icon name with (), while labels are declared by surrounding the text with [].To begin an architecture diagram, use the keyword architecture-beta, followed by your groups, services, edges, and junctions. While each of the 3 building blocks can be declared in any order, care must be taken to ensure the identifier was previously declared by another component.Groups ​The syntax for declaring a group is:group {group id}({icon name})[{title}] (in {parent id})?Put together:group public_api(cloud)[Public API]creates a group identified as public_api, uses the icon cloud, and has the label Public API.Additionally, groups can be placed within a group using the optional in keywordgroup private_api(cloud)[Private API] in public_apiServices ​The syntax for declaring a service is:service {service id}({icon name})[{title}] (in {parent id})?Put together:service database1(database)[My Database]creates the service identified as database1, using the icon database, with the label My Database.If the service belongs to a group, it can be placed inside it through the optional in keywordservice database1(database)[My Database] in private_apiEdges ​The syntax for declaring an edge is:{serviceId}{{group}}?:{T|B|L|R} {<}?--{>}? {T|B|L|R}:{serviceId}{{group}}?Edge Direction ​The side of the service the edge comes out of is specified by adding a colon (:) to the side of the service connecting to the arrow and adding L|R|T|BFor example:db:R -- L:servercreates an edge between the services db and server, with the edge coming out of the right of db and the left of server.db:T -- L:servercreates a 90 degree edge between the services db and server, with the edge coming out of the top of db and the left of server.Arrows ​Arrows can be added to each side of an edge by adding < before the direction on the left, and/or > after the direction on the right.For example:subnet:R --> L:gatewaycreates an edge with the arrow going into the gateway serviceEdges out of Groups ​To have an edge go from a group to another group or service within another group, the {group} modifier can be added after the serviceId.For example:service server[Server] in groupOne service subnet[Subnet] in groupTwo server{group}:B --> T:subnet{group}creates an edge going out of groupOne, adjacent to server, and into groupTwo, adjacent to subnet.It's important to note that groupIds cannot be used for specifying edges and the {group} modifier can only be used for services within a group.Junctions ​Junctions are a special type of node which acts as a potential 4-way split between edges.The syntax for declaring a junction is:junction {junction id} (in {parent id})?Code:mermaidCtrl + Enter|Run ▶Icons ​By default, architecture diagram supports the following icons: cloud, database, disk, internet, server. Users can use any of the 200,000+ icons available in iconify.design, or add other custom icons, by registering an icon pack.After the icons are installed, they can be used in the architecture diagram by using the format "name:icon-name", where name is the value used when registering the icon pack.Code:mermaidCtrl + Enter|Run ▶

```

```

**Pattern 2:** For example:

```
db:R -- L:server
```

**Pattern 3:** For example:

```
subnet:R --> L:gateway
```

**Pattern 4:** For example:

```
service server[Server] in groupOne
service subnet[Subnet] in groupTwo

server{group}:B --> T:subnet{group}
```

**Pattern 5:** Example: UpdateRelStyle(from, to, ?textColor, ?lineColor, ?offsetX, ?offsetY)

```
UpdateRelStyle(customerA, bankA, "red", "blue", "-40", "60")
UpdateRelStyle(customerA, bankA, $offsetX="-40", $offsetY="60", $lineColor="blue", $textColor="red")
UpdateRelStyle(customerA, bankA, $offsetY="60")
```

**Pattern 6:** Optionally you can end a method/function definition with the data type that will be returned (note: there must be a space between the final ) and the return type). An example:

```
)
```

**Pattern 7:** Cardinality can be easily defined by placing the text option within quotes " before or after a given arrow. For example:

```
"
```

**Pattern 8:** Diagram Syntax ​Mermaid's syntax is used to create diagrams. You'll find that it is not too tricky and can be learned in a day. The next sections dive deep into the syntax of each diagram type.Syntax, together with Deployment and Configuration constitute the whole of Mermaid.Diagram Examples can be found in the Mermaid Live Editor, it is also a great practice area.Syntax Structure ​One would notice that all Diagrams definitions begin with a declaration of the diagram type, followed by the definitions of the diagram and its contents. This declaration notifies the parser which kind of diagram the code is supposed to generate. The only exception to this a Frontmatter configuration.Line comments can ignore anything on the line after '%% '.Unknown words and misspellings will break a diagram, while parameters silently fail.Example : The code below is for an Entity Relationship Diagram, specified by the erDiagram declaration. What follows is the definition of the different Entities represented in it.Code:mermaidCtrl + Enter|Run ▶The Getting Started section can also provide some practical examples of mermaid syntax.Diagram Breaking ​One should beware the use of some words or symbols that can break diagrams. These words or symbols are few and often only affect specific types of diagrams. The table below will continuously be updated.Diagram BreakersReasonSolutionComments%%{``}%%Similar to Directives confuses the renderer.In comments using %%, avoid using "{}".Flow-Charts'end'The word "End" can cause Flowcharts and Sequence diagrams to breakWrap them in quotation marks to prevent breakage.Nodes inside NodesMermaid gets confused with nested shapeswrap them in quotation marks to prevent breakingMermaid Live Editor ​Now, that you've seen what you should not add to your diagrams, you can play around with them in the Mermaid Live Editor.Configuration ​Configuration is the third part of Mermaid, after deployment and syntax. It deals with the different ways that Mermaid can be customized across different deployments.If you are interested in altering and customizing your Mermaid Diagrams, you will find the methods and values available for Configuration here. It includes themes. This section will introduce the different methods of configuring the behaviors and appearances of Mermaid Diagrams. The following are the most commonly used methods, and they are all tied to Mermaid Deployment methods.Configuration Section in the Live Editor. ​Here you can edit certain values to change the behavior and appearance of the diagram.Each of these techniques are functionally equivalent, but better for different deployments.The initialize() call ​Used when Mermaid is called via an API, or through a <script> tag.Frontmatter for diagram code ​Frontmatter is the term for adding YAML metadata at the start of code. This allows for reconfiguration of a diagram before it is rendered. You can pass metadata Frontmatter with your definition by adding --- to the lines before and after the definition. This 'triple dash' MUST be the only character on the first line.Frontmatter uses YAML syntax. It requires any indentation to be consistent and settings are case sensitive. Mermaid will silently ignore misspelling, but badly formed parameters will break the diagram.Code:mermaidCtrl + Enter|Run ▶Directives ​Allows for the limited reconfiguration of a diagram just before it is rendered. It can alter the font style, color and other aesthetic aspects of the diagram. You can pass a directive alongside your definition inside %%{ }%%. It can be done either above or below your diagram definition.Theme Manipulation ​An application of using Directives to change Themes. Theme is a value within Mermaid's configuration that dictates the color scheme for diagrams.Layout and look ​We've restructured how Mermaid renders diagrams, enabling new features like selecting layout and look. Currently, this is supported for flowcharts and state diagrams, with plans to extend support to all diagram types.Selecting Diagram Looks ​Mermaid offers a variety of styles or “looks” for your diagrams, allowing you to tailor the visual appearance to match your specific needs or preferences. Whether you prefer a hand-drawn or classic style, you can easily customize your diagrams.Available Looks:Hand-Drawn Look: For a more personal, creative touch, the hand-drawn look brings a sketch-like quality to your diagrams. This style is perfect for informal settings or when you want to add a bit of personality to your diagrams.Classic Look: If you prefer the traditional Mermaid style, the classic look maintains the original appearance that many users are familiar with. It’s great for consistency across projects or when you want to keep the familiar aesthetic.How to Select a Look:You can select a look by adding the look parameter in the metadata section of your Mermaid diagram code. Here’s an example:Code:mermaidCtrl + Enter|Run ▶Selecting Layout Algorithms ​In addition to customizing the look of your diagrams, Mermaid Chart now allows you to choose different layout algorithms to better organize and present your diagrams, especially when dealing with more complex structures. The layout algorithm dictates how nodes and edges are arranged on the page.Supported Layout Algorithms: ​Dagre (default): This is the classic layout algorithm that has been used in Mermaid for a long time. It provides a good balance of simplicity and visual clarity, making it ideal for most diagrams.ELK: For those who need more sophisticated layout capabilities, especially when working with large or intricate diagrams, the ELK (Eclipse Layout Kernel) layout offers advanced options. It provides a more optimized arrangement, potentially reducing overlapping and improving readability. This is not included out the box but needs to be added when integrating mermaid for sites/applications that want to have elk support.How to Select a Layout Algorithm: ​You can specify the layout algorithm directly in the metadata section of your Mermaid diagram code. Here’s an example:Code:mermaidCtrl + Enter|Run ▶In this example, the layout: elk line configures the diagram to use the ELK layout algorithm, along with the hand drawn look and forest theme.Customizing ELK Layout: ​When using the ELK layout, you can further refine the diagram’s configuration, such as how nodes are placed and whether parallel edges should be combined:To combine parallel edges, use mergeEdges: true | false.To configure node placement, use nodePlacementStrategy with the following options: SIMPLENETWORK_SIMPLEXLINEAR_SEGMENTSBRANDES_KOEPF (default)Example configuration:--- config: layout: elk elk: mergeEdges: true nodePlacementStrategy: LINEAR_SEGMENTS --- flowchart LR A[Start] --> B{Choose Path} B -->|Option 1| C[Path 1] B -->|Option 2| D[Path 2]Using Dagre Layout with Classic Look: ​Another example:--- config: layout: dagre look: classic theme: default --- flowchart LR A[Start] --> B{Choose Path} B -->|Option 1| C[Path 1] B -->|Option 2| D[Path 2]These options give you the flexibility to create diagrams that not only look great but are also arranged to best suit your data’s structure and flow.When integrating Mermaid, you can include look and layout configuration with the initialize call. This is also where you add the loading of elk.

```
erDiagram
```

### Example Code Patterns

**Example 1** (swift):
```swift
group {group id}({icon name})[{title}] (in {parent id})?
```

## Reference Files

This skill includes comprehensive documentation in `references/`:

- **syntax.md** - Syntax documentation

Use `view` to read specific reference files when detailed information is needed.

## Working with This Skill

### For Beginners
Start with the getting_started or tutorials reference files for foundational concepts.

### For Specific Features
Use the appropriate category reference file (api, guides, etc.) for detailed information.

### For Code Examples
The quick reference section above contains common patterns extracted from the official docs.

## Resources

### references/
Organized documentation extracted from official sources. These files contain:
- Detailed explanations
- Code examples with language annotations
- Links to original documentation
- Table of contents for quick navigation

### scripts/
Add helper scripts here for common automation tasks.

### assets/
Add templates, boilerplate, or example projects here.

## Notes

- This skill was automatically generated from official documentation
- Reference files preserve the structure and examples from source docs
- Code examples include language detection for better syntax highlighting
- Quick reference patterns are extracted from common usage examples in the docs

## Updating

To refresh this skill with updated documentation:
1. Re-run the scraper with the same configuration
2. The skill will be rebuilt with the latest information
