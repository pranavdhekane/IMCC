# MongoDB Syntax & Keyword Guide (ADBMS Assignment 4)

A clear, plain-English reference to **every symbol, method, and `$` keyword** in MongoDB so you can read and write queries on your own without guessing.

---

## 1. The Big Picture: 3 Rules That Explain Almost Everything

### Rule 1: The Standard Sentence Structure
Almost every MongoDB query follows one pattern:

```text
db . <CollectionName> . <method>( <arguments> )
```

Example:
```javascript
db.Students.find({ Grade: "A" })
│     │      │         │
│     │      │         └─ Filter: which documents you want
│     │      └─────────── Action: find / insert / update / delete / aggregate
│     └────────────────── Collection (like a SQL table)
└──────────────────────── Current database (College)
```

---

### Rule 2: What Each Bracket Means
Never mix up the 3 bracket types:

| Bracket | Name | What it means in MongoDB | Example |
|---|---|---|---|
| `( ... )` | **Parentheses** | Calls a method / passes inputs | `.find(...)`, `.skip(3)`, `.limit(2)` |
| `{ ... }` | **Curly braces** | An **object** (`key: value` pairs) — used for documents, filters, and operators | `{ StudName: "Aditi" }`, `{ $gt: 5 }` |
| `[ ... ]` | **Square brackets** | A **list / array** of multiple values or documents | `["A", "C"]`, `["Cycling", "Music"]` |

**Quick pattern tip:** Whenever you use a `$` operator (like `$gt`, `$in`, `$set`), it lives inside its own `{ ... }`!
```javascript
{ StudRollNo: { $gt: 5 } }
//            ▲        ▲
//            └─ operator object attached to StudRollNo
```

---

### Rule 3: Why `$` (Dollar Sign) Appears in Two Places

1. **`$` as a KEY name (`$gt`, `$set`, `$in`, `$group`) = A MongoDB Operator / Command**
   ```javascript
   { StudRollNo: { $gt: 5 } }     // $gt means "greater than"
   { $set: { Grade: "A" } }       // $set means "change this field"
   ```

2. **`$` inside QUOTES in `aggregate()` (`"$Grade"`, `"$$ROOT"`) = Read from the Document**
   * `"Grade"` (no `$`) = the literal word `"Grade"`
   * `"$Grade"` (one `$`) = *"take the value stored in the `Grade` field of each document"* (`"A"`, `"B"`, `"C"`)
   * `"$$ROOT"` (two `$$`) = a built-in system variable meaning *"the entire current document"*

---

## 2. Shell Commands (Before Writing Queries)

| Command | Meaning | Example / Notes |
|---|---|---|
| `mongosh` | Connect terminal to running `mongod` server | Run in PowerShell / CMD |
| `show dbs` | List databases that have data saved | Won't show empty DBs yet |
| `use <name>` | Switch to a database (or create it on first insert) | `use College` |
| `db` | Print the name of your current database | Should print `College` |
| `show collections` | List all collections in the current database | Should show `Students` |
| `cls` | Clear the terminal screen | Keeps output tidy |
| `exit` | Close `mongosh` | Back to PowerShell / CMD |

---

## 3. Method Signatures (How Many `{ ... }` Go Inside `( ... )`?)

### A. Create & Insert

| Method | Arguments | Example |
|---|---|---|
| `db.createCollection("Students")` | Collection name string | Explicitly creates an empty collection (optional; inserting auto-creates it). |
| `db.Students.insertOne( doc )` | **1** object `{ ... }` | `db.Students.insertOne({ StudRollNo: 1, StudName: "Aditi", Grade: "A" })` |
| `db.Students.insertMany( [docs] )` | **1** array `[ { ... }, { ... } ]` | `db.Students.insertMany([ { StudRollNo: 1, ... }, { StudRollNo: 2, ... } ])` |

---

### B. Read, Count & Delete (Take **1** Filter Object)

Think of `<filter>` as SQL's `WHERE` clause. Empty `{}` (or nothing `()`) means **"match all documents"**.

| Method | What it does | Example |
|---|---|---|
| `db.Students.find( filter )` | Returns matching documents | `db.Students.find({ Grade: "A" })` |
| `db.Students.find()` | Returns **all** documents | Same as `db.Students.find({})` |
| `db.Students.countDocuments( filter )` | Counts matching documents | `db.Students.countDocuments({ Grade: "B" })` |
| `db.Students.countDocuments()` | Counts **all** documents | Replaces deprecated `db.Students.count()` |
| `db.Students.deleteOne( filter )` | Deletes the **first** matching document | `db.Students.deleteOne({ StudRollNo: 4 })` |
| `db.Students.deleteMany( filter )` | Deletes **all** matching documents | `db.Students.deleteMany({ Grade: "C" })` |

---

### C. Update (Takes **2** Objects: Filter + Change)

Updates ALWAYS need **two** `{ ... }` objects separated by a comma:

```javascript
db.Students.updateOne(
  { /* 1. FILTER: WHO to update */ },
  { /* 2. UPDATE: WHAT to change */ }
)
```

| Method | What it does | Example |
|---|---|---|
| `updateOne(filter, update)` | Updates only the **first** match | `db.Students.updateOne({ StudName: "Smith" }, { $set: { Grade: "A" } })` |
| `updateMany(filter, update)` | Updates **every** match | `db.Students.updateMany({ StudRollNo: { $in: [2, 3] } }, { $unset: { Fees: "" } })` |

---

### D. Drop (Delete Entire Collection or Database)

| Method | What it does | Example |
|---|---|---|
| `db.Students.drop()` | Deletes the `Students` collection | Returns `true` |
| `db.dropDatabase()` | Deletes the current database (`db`) | Run `db` first to verify you're in `College`! |

---

## 4. Complete Keyword Reference (With Examples)

### 4.1 Comparison Operators (Inside `find` / `countDocuments` / `delete` / `update` filters)

| Keyword | Meaning | SQL Equivalent | Example |
|---|---|---|---|
| `$eq` | Equal to (`=`) | `= 5` | `{ StudRollNo: { $eq: 5 } }` *(same as `{ StudRollNo: 5 }`)* |
| `$ne` | Not equal (`!=`) | `!= "C"` | `{ Grade: { $ne: "C" } }` |
| `$gt` | Greater than (`>`) | `> 5` | `{ StudRollNo: { $gt: 5 } }` |
| `$gte` | Greater than or equal (`>=`) | `>= 3` | `{ StudRollNo: { $gte: 3 } }` |
| `$lt` | Less than (`<`) | `< 7` | `{ StudRollNo: { $lt: 7 } }` |
| `$lte` | Less than or equal (`<=`) | `<= 7` | `{ StudRollNo: { $lte: 7 } }` |
| **Range** | Combine two in one `{ ... }` | `BETWEEN 3 AND 7` | `{ StudRollNo: { $gte: 3, $lte: 7 } }` |

---

### 4.2 Array & Multiple-Value Operators

| Keyword | Meaning | Example | Explanation |
|---|---|---|---|
| **`$in`** | Matches if value (or array element) is **in** the list | `{ Grade: { $in: ["A", "C"] } }` | Grade is `'A'` OR `'C'` |
| **`$in`** on array | Matches if document array contains **any** item in list | `{ Hobbies: { $in: ["Music", "Chess"] } }` | Has `"Music"` OR `"Chess"` |
| **`$nin`** | **Not in** — matches if **none** of the list items match | `{ Hobbies: { $nin: ["Gaming", "Dance"] } }` | Has neither `"Gaming"` nor `"Dance"` |
| Direct match on array | Matches if array contains that single value | `{ Hobbies: "Cycling" }` | Any student whose `Hobbies` has `"Cycling"` |

---

### 4.3 Logical Operators

| Pattern | Meaning | Example |
|---|---|---|
| **Implicit AND** | Comma-separated fields in `{ ... }` must **all** be true | `db.Students.find({ Grade: "A", Hobbies: "Cycling" })` |
| **`$and`** | Explicit list of conditions that must **all** be true | `db.Students.find({ $and: [ { Grade: "A" }, { Fees: { $gt: 44000 } } ] })` |
| **`$or`** | Takes `[ ... ]`; **at least one** condition must be true | `db.Students.find({ $or: [ { Grade: "A" }, { Grade: "C" } ] })` |

---

### 4.4 Pattern Matching (Regex)

MongoDB uses **regular expressions** instead of SQL `LIKE`:

```javascript
db.Students.find({ StudName: /^A.*I$/i })
//                           ││ │ │││
//       opening slash ──────┘│ │ ││└─ i = case-insensitive flag
//       ^ = starts with A ───┘ │ │└── closing slash
//       .* = any chars ────────┘ └─── $ = ends with I
```

| Syntax | Meaning | Matches |
|---|---|---|
| `/^A/` | Starts with capital `A` | `"Aditi"`, `"Anjali"` |
| `/i$/` | Ends with lowercase `i` | `"Aditi"`, `"Anjali"` |
| `/^A.*I$/i` | Starts with `A`, ends with `I` (any case) | `"Aditi"`, `"Anjali"`, `"AVANI"` |
| `/ra/i` | Contains `"ra"` anywhere | `"Meera"`, `"Kiran"` |
| `{ $regex: "^A.*I$", $options: "i" }` | Explicit `$regex` object form (same meaning) | `"Aditi"`, `"Anjali"` |

---

### 4.5 Update Operators (Inside the 2nd `{ ... }` of `updateOne` / `updateMany`)

| Keyword | What it does | Example |
|---|---|---|
| **`$set`** | Changes (or adds) specific fields without touching others | `{ $set: { Grade: "A" } }` |
| **`$inc`** | Adds `+n` or `-n` to a numeric field | `{ $inc: { StudRollNo: 1 } }` |
| **`$unset`** | Completely deletes a field from matching docs | `{ $unset: { Fees: "" } }` |

---

### 4.6 Cursor Modifiers (Chained After `.find(...)`)

| Method | Meaning | Example |
|---|---|---|
| **`.sort({ field: 1 })`** | Order results (`1` = ascending, `-1` = descending) | `db.Students.find().sort({ StudRollNo: 1 })` |
| **`.skip(n)`** | Skip the first `n` documents | `db.Students.find().skip(3)` |
| **`.limit(n)`** | Return at most `n` documents | `db.Students.find().skip(3).limit(2)` |

---

### 4.7 Aggregation & `$group` Keywords

`aggregate([ ... ])` takes a **pipeline** (an array `[ ... ]` of stages that process data step by step):

```javascript
db.Students.aggregate([
  {
    $group: {
      _id: "$Grade",              // 1. Group key (every distinct Grade becomes a bucket)
      totalStudents: { $sum: 1 }, // 2. Add 1 for each doc in that bucket
      students: { $push: "$$ROOT" } // 3. Push the full document into a 'students' array
    }
  },
  { $sort: { _id: 1 } }           // 4. Optional second stage: sort groups A -> Z
])
```

| Keyword | Role inside `$group` |
|---|---|
| **`aggregate([...])`** | Runs pipeline stages in order (`stage 1` → `stage 2` → ...) |
| **`$group`** | Groups documents by a key (like SQL `GROUP BY`) |
| **`_id`** | **Required** inside `$group` — defines what field to group by (e.g. `"$Grade"`) |
| **`$sum: 1`** | Counts documents per group (or `$sum: "$Fees"` to sum all fees per group) |
| **`$push`** | Collects values/docs per group into an array (e.g. `"$StudName"` or `"$$ROOT"`) |
| **`"$$ROOT"`** | System variable representing the entire original document |

---

## 5. Five Common Mistakes to Avoid

1. **Forgetting `$set` in an update:**
   * Wrong: `db.Students.updateOne({ StudName: "Smith" }, { Grade: "A" })` → throws an error (`Update document requires atomic operators`).
   * Right: `db.Students.updateOne({ StudName: "Smith" }, { $set: { Grade: "A" } })`

2. **Wrong casing in field names (`Fees` vs `fees`):**
   * MongoDB field names are **case-sensitive**. If inserted as `Fees`, `{ $unset: { fees: "" } }` does nothing!

3. **Using `updateOne` when you meant `updateMany`:**
   * For Q16 (`RollNo: 2` and `RollNo: 3`), `updateOne` would only remove `Fees` from the first matching student. Always use `updateMany` for multiple documents.

4. **Forgetting quotes vs slashes:**
   * `{ StudName: "Aditi" }` → exact text match.
   * `{ StudName: /^A.*I$/i }` → regex pattern match (`/.../` has **no** quotes around it).

5. **Confusing `"Grade"` and `"$Grade"` in `$group`:**
   * `_id: "Grade"` puts everyone into one group literally named `"Grade"`.
   * `_id: "$Grade"` groups by each student's actual grade (`"A"`, `"B"`, `"C"`).
