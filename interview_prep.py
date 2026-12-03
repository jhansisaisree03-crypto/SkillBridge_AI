
INTERVIEW_QUESTIONS = {
    "Python": [
        {
            "question": "What are the main features of Python?",
            "answer": "Python is a high-level, interpreted, general-purpose programming language. Its main features include simple syntax, readability, portability, object-oriented programming support, and a large collection of libraries."
        },
        {
            "question": "What is the difference between a list and a tuple?",
            "answer": "A list is mutable, which means its elements can be changed after creation. A tuple is immutable, so its elements cannot be changed after creation. Lists use square brackets [], while tuples use parentheses ()."
        },
        {
            "question": "Explain the concept of object-oriented programming in Python.",
            "answer": "Object-oriented programming is a programming approach based on classes and objects. Its main concepts are encapsulation, inheritance, polymorphism, and abstraction. It helps organize code and supports reusability."
        }
    ],

    "SQL": [
        {
            "question": "What is the difference between DELETE, DROP and TRUNCATE?",
            "answer": "DELETE removes selected rows from a table and can use a WHERE condition. TRUNCATE removes all rows from a table while keeping its structure. DROP removes the entire table, including its structure and data."
        },
        {
            "question": "What is a primary key and a foreign key?",
            "answer": "A primary key uniquely identifies each record in a table and cannot contain NULL values. A foreign key is a column that references a primary key in another table and helps establish relationships between tables."
        },
        {
            "question": "Explain the difference between WHERE and HAVING.",
            "answer": "WHERE filters individual rows before grouping. HAVING filters groups after GROUP BY is applied. HAVING is commonly used with aggregate functions such as COUNT, SUM, and AVG."
        }
    ],

    "Machine Learning": [
        {
            "question": "What is Machine Learning?",
            "answer": "Machine Learning is a branch of Artificial Intelligence that enables computers to learn patterns from data and make predictions or decisions without being explicitly programmed for every task."
        },
        {
            "question": "Explain supervised and unsupervised learning.",
            "answer": "Supervised learning uses labelled data, where the correct output is already known. Unsupervised learning uses unlabelled data to discover hidden patterns or groups. Classification and regression are supervised tasks, while clustering is an unsupervised task."
        },
        {
            "question": "What is overfitting in Machine Learning?",
            "answer": "Overfitting occurs when a model learns the training data too closely, including noise. It performs well on training data but poorly on unseen data. It can be reduced using regularization, cross-validation, and more training data."
        }
    ],

    "Deep Learning": [
        {
            "question": "What is Deep Learning?",
            "answer": "Deep Learning is a subset of Machine Learning that uses neural networks with multiple layers to learn complex patterns from large amounts of data."
        },
        {
            "question": "What is an artificial neural network?",
            "answer": "An artificial neural network is a computing model inspired by the human brain. It consists of interconnected artificial neurons arranged in input, hidden, and output layers."
        },
        {
            "question": "What is the role of activation functions?",
            "answer": "Activation functions introduce non-linearity into neural networks. They help networks learn complex relationships. Common examples include ReLU, sigmoid, and tanh."
        }
    ],

    "HTML": [
        {
            "question": "What is HTML?",
            "answer": "HTML stands for HyperText Markup Language. It is used to structure content on web pages using elements such as headings, paragraphs, images, links, and forms."
        },
        {
            "question": "What is the difference between HTML elements and attributes?",
            "answer": "An HTML element consists of a start tag, content, and sometimes an end tag. Attributes provide additional information about an element. For example, href is an attribute of an anchor element."
        },
        {
            "question": "What are semantic HTML elements?",
            "answer": "Semantic HTML elements clearly describe their meaning to browsers and developers. Examples include header, nav, main, section, article, and footer."
        }
    ],

    "CSS": [
        {
            "question": "What is CSS?",
            "answer": "CSS stands for Cascading Style Sheets. It is used to control the appearance and layout of web pages, including colours, fonts, spacing, borders, and responsiveness."
        },
        {
            "question": "Explain the difference between Flexbox and Grid.",
            "answer": "Flexbox is mainly designed for one-dimensional layouts, either a row or a column. CSS Grid is designed for two-dimensional layouts involving rows and columns."
        },
        {
            "question": "What is responsive web design?",
            "answer": "Responsive web design makes websites adapt to different screen sizes and devices. It uses flexible layouts, relative units, responsive images, and CSS media queries."
        }
    ],

    "JavaScript": [
        {
            "question": "What is JavaScript?",
            "answer": "JavaScript is a programming language used to make web pages interactive. It can handle user actions, update webpage content, validate forms, and communicate with servers."
        },
        {
            "question": "What is the difference between let, const and var?",
            "answer": "var is function-scoped, while let and const are block-scoped. let allows reassignment. const does not allow reassignment of the variable binding. var can also be redeclared in the same scope."
        },
        {
            "question": "What is the DOM?",
            "answer": "DOM stands for Document Object Model. It represents an HTML document as a tree of objects. JavaScript can use the DOM to access and modify webpage elements and content."
        }
    ],

    "React": [
        {
            "question": "What is React?",
            "answer": "React is a JavaScript library used to build user interfaces. It uses reusable components and helps developers create interactive applications."
        },
        {
            "question": "What are React components?",
            "answer": "Components are reusable building blocks of a React application. Each component can contain its own structure, logic, and appearance."
        },
        {
            "question": "What is the difference between props and state?",
            "answer": "Props are data passed from a parent component to a child component. State is data managed inside a component and can change over time, causing the interface to update."
        }
    ],

    "Flask": [
        {
            "question": "What is Flask?",
            "answer": "Flask is a lightweight Python web framework used to build websites and web applications. It provides routing, request handling, and template support."
        },
        {
            "question": "What are routes in Flask?",
            "answer": "Routes connect URLs to Python functions. The @app.route decorator is used to define which function should run when a user visits a particular URL."
        },
        {
            "question": "What is the purpose of templates in Flask?",
            "answer": "Flask templates are used to generate dynamic HTML pages. They commonly use the Jinja2 template engine to display data passed from Python functions."
        }
    ],

    "Power BI": [
        {
            "question": "What is Power BI?",
            "answer": "Power BI is a business intelligence and data visualization tool developed by Microsoft. It helps users connect, transform, analyze, and visualize data through interactive reports and dashboards."
        },
        {
            "question": "What is the difference between a report and a dashboard?",
            "answer": "A report can contain multiple pages with detailed visualizations based on a dataset. A dashboard is typically a single-page collection of important visual tiles used to monitor key information."
        },
        {
            "question": "What is DAX?",
            "answer": "DAX stands for Data Analysis Expressions. It is a formula language used in Power BI to create measures, calculated columns, and calculated tables."
        }
    ],

    "Excel": [
        {
            "question": "What is a Pivot Table?",
            "answer": "A Pivot Table is an Excel feature used to summarize and analyze large datasets. It helps group, calculate, and compare information without changing the original data."
        },
        {
            "question": "Explain VLOOKUP and XLOOKUP.",
            "answer": "VLOOKUP searches for a value in the first column of a table and returns a value from another column. XLOOKUP is a more flexible function that can search in different directions and provides easier handling of missing results."
        },
        {
            "question": "What is conditional formatting?",
            "answer": "Conditional formatting automatically changes the appearance of cells based on specified conditions. It helps highlight values, identify trends, and find important information."
        }
    ],

    "TensorFlow": [
        {
            "question": "What is TensorFlow?",
            "answer": "TensorFlow is an open-source machine learning framework used to build, train, and deploy machine learning and deep learning models."
        },
        {
            "question": "What are tensors?",
            "answer": "Tensors are multidimensional arrays used to represent data in TensorFlow. A scalar is a zero-dimensional tensor, a vector is one-dimensional, and a matrix is two-dimensional."
        },
        {
            "question": "What is the purpose of TensorFlow in Deep Learning?",
            "answer": "TensorFlow provides tools to create neural networks, train models, perform calculations, and deploy deep learning applications."
        }
    ],

    "PyTorch": [
        {
            "question": "What is PyTorch?",
            "answer": "PyTorch is an open-source machine learning framework used to build and train neural networks. It provides tensor operations and automatic differentiation."
        },
        {
            "question": "What is an autograd system?",
            "answer": "Autograd is PyTorch's automatic differentiation system. It calculates gradients of operations, which are used to update model parameters during training."
        },
        {
            "question": "What is the difference between a tensor and a NumPy array?",
            "answer": "Both represent multidimensional data. PyTorch tensors support GPU computation and automatic differentiation, while NumPy arrays are primarily designed for numerical computation on CPUs."
        }
    ],

    "AWS": [
        {
            "question": "What is AWS?",
            "answer": "AWS stands for Amazon Web Services. It is a cloud computing platform that provides services such as computing, storage, databases, networking, and security."
        },
        {
            "question": "What is cloud computing?",
            "answer": "Cloud computing is the delivery of computing resources such as servers, storage, and databases over the internet, usually on a pay-as-you-go basis."
        },
        {
            "question": "What are EC2 and S3?",
            "answer": "Amazon EC2 provides virtual computing servers in the cloud. Amazon S3 is an object storage service used to store and retrieve files and other data."
        }
    ],

    "MySQL": [
        {
            "question": "What is MySQL?",
            "answer": "MySQL is an open-source relational database management system. It uses SQL to create, manage, and retrieve data stored in tables."
        },
        {
            "question": "What are SQL joins?",
            "answer": "SQL joins combine related rows from two or more tables. Common types include INNER JOIN, LEFT JOIN, RIGHT JOIN, and CROSS JOIN."
        },
        {
            "question": "What is database normalization?",
            "answer": "Database normalization is the process of organizing data into related tables to reduce duplication and improve data integrity. Common normal forms include 1NF, 2NF, and 3NF."
        }
    ],

    "MongoDB": [
        {
            "question": "What is MongoDB?",
            "answer": "MongoDB is a NoSQL document-oriented database. It stores data in flexible documents rather than traditional relational tables."
        },
        {
            "question": "What is a document in MongoDB?",
            "answer": "A document is a record in MongoDB stored in BSON format. It contains field-value pairs and can include nested objects and arrays."
        },
        {
            "question": "What is the difference between SQL and NoSQL?",
            "answer": "SQL databases commonly store structured data in related tables with predefined schemas. NoSQL databases support different data models, such as documents and key-value pairs, and often provide more flexible schemas."
        }
    ]
}


def generate_interview_questions(missing_skills):

    interview_questions = {}

    for skill in missing_skills:

        if skill in INTERVIEW_QUESTIONS:
            interview_questions[skill] = INTERVIEW_QUESTIONS[skill]

    return interview_questions
