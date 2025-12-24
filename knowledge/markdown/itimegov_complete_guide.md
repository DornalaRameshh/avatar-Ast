iTimeGov Application Knowledge Base for AI Chatbot
Document Purpose
This knowledge base provides comprehensive information about the iTimeGov application to enable an AI-powered avatar chatbot to answer user questions, guide navigation, and provide contextual help.

1. APPLICATION OVERVIEW
What is iTimeGov?
iTimeGov is an enterprise-grade time tracking and project management application that enables organizations to:

Track employee work hours against projects and tasks
Manage project budgets using Earned Value Management (EVM)
Handle approval workflows for timesheets and project changes
Generate comprehensive reports on productivity and project performance
Maintain strict role-based access control (RBAC)

Core Capabilities

Time Tracking: Log work hours in daily or weekly view modes
Project Management: Create and manage projects with tasks, members, budgets, milestones, and baselines
Approval Workflows: Submit and approve timesheets, task requests, and baseline changes
Customer Management: Maintain customer and contact information
Reporting & Analytics: View performance metrics using EVM methodology
Administration: Manage users, roles, and permissions

User Roles

Normal User/Employee: Can log time, view assigned tasks, submit timesheets
Manager: Can approve timesheets, manage team projects, view team reports
Admin: Full system access with unrestricted permissions


2. MODULE-BY-MODULE FUNCTIONALITY
LOGIN MODULE
Purpose: Secure user authentication
How to Log In:

Enter your email address
Enter your password
Optionally check "Remember Me"
Click "Sign In"

Troubleshooting:

If you forgot your password, click "Forgot Password" link
Invalid credentials will show an error message
Contact your administrator if you cannot access your account

Security Features:

Password is masked during entry
Secure backend authentication
Role-based access after login


DASHBOARD MODULE
Purpose: Provides quick overview of your work status
What You'll See:

Summary Cards:

Total Hours logged
Active Projects count
Pending Approvals count
Total Tasks assigned


Quick Actions (shortcuts to):

Log Time
View Approvals
Access Projects
View Reports


Recent Activity: Last 5 system updates including approvals, project creation, and time entries

How to Navigate:

Click any Quick Action button to jump to that module
Click "View All Activity" to see complete activity history
Dashboard data updates automatically and is read-only

Role-Based Display:

Data shown depends on your role (Employee sees only their data, Admin sees all)


TRACK (TIME TRACKING) MODULE
Purpose: Record and manage work hours against projects and tasks
Two View Modes:
Week View:

Displays Monday-Friday grid
Log hours per Project → Labour Category → Task
Automatic calculations (row totals, daily totals, weekly total)
Click "Add Row" to add new project/task combinations
Edit hours inline in the grid

Day View:

Shows entries for a single selected date
Quick Entry section for rapid logging
Displays all entries with status (Draft/Submitted/Pending/Rejected)
Shows Day Summary with total hours

How to Log Time:
Method 1: Using Week/Day View Grid

Select Week or Day view using toggle
Navigate to desired date/week
Enter hours in the appropriate cells
Hours are saved as "Draft" automatically

Method 2: Using Add Timesheet Button

Click "Add Timesheet" button
Fill in required fields:

Project (mandatory)
Task (mandatory)
Date (mandatory)
Hours (mandatory)


Optional fields: Labour Category, Description, Tags, Attachments
Click Save (entry is marked as "Submitted")

Submitting Time for Approval:

After logging time, click "Submit Timesheet"
Click "Raise Approval" to send for manager review
Once submitted, entries become read-only

Entry Status Types:

Draft: Editable, not yet submitted
Submitted: Submitted but approval not raised
Pending: Raised for approval, read-only
Rejected: Returned for correction, editable

Editing Time Entries:

You can only edit entries in "Draft" or "Rejected" status
Pending and Approved entries are locked
Rejected entries must be corrected and resubmitted

User Permissions:

Normal Users: See and submit only their own entries
Managers/Admins: Can select and manage team members' entries using user dropdown

Important Rules:

Backdated edits may require backtrack approval
Locked entries cannot be modified
Only rejected cells become editable after rejection


APPROVALS MODULE
Purpose: Review and manage approval requests
Available Tabs (role-dependent):
1. Timesheet Approvals

View submitted time entries
See employee, project, task, hours, billing, cost, status
Approve or reject entries (Manager/Admin only)

2. Task Request Approvals

View task extension or change requests
See request details, requester, reason, proposed dates
Approve or reject requests (Manager/Admin only)

3. Baseline Request Approvals (Manager/Admin only)

View project baseline change requests
See manager status, admin status, final status
Perform approval based on role

Role-Based Access:
Normal User:

See only Timesheet and Task Request tabs
View only their own requests
Cannot approve or reject
Screen is read-only

Manager:

See all three tabs
View team members' entries
Can approve/reject timesheets and task requests
Bulk actions supported

Admin:

Full access to all tabs
View all users' requests
Approve/reject any request
Perform bulk actions
Complete final approvals

Summary Cards Display:

Total Pending
Total Approved
Total Rejected
Pending Timesheets

How to Approve/Reject:

Select one or more entries using checkboxes
Click "Approve" or "Reject" button
Confirmation dialog appears
Action is processed and table refreshes


PROJECTS MODULE
Purpose: Manage and maintain projects
Projects List Screen:
Information Displayed:

Project ID (clickable)
Project Name (clickable)
Client
Contact
Status (Active/Completed/On Hold)
Start Date / End Date
Created By

Navigation:

Click Project ID or Project Name to open Project Detail page
Access level is permission-controlled

Role-Based Access:
Normal User:

See only assigned projects
Read-only access
Only "View" icon visible
Cannot create, edit, or delete projects

Manager:

See assigned projects
Can create projects (if granted)
Can edit/delete projects (permission-based)
Action icons appear on selection

Admin:

See all projects
Full unrestricted access
Create, view, edit, delete any project
Export project data

How to Create a Project:

Click "Add Project" button (Manager/Admin only)
Fill in required fields:

Project Name (mandatory)
Description, Client, Contact, Manager
Status (default: Active)
Start Date, End Date
Estimated Hours, Budget
Private Project option


Click "Create Project"

Actions Available (selection-based):

Single selection: View, Edit, Delete
Multiple selection: Delete (bulk)
Normal users never see Edit/Delete actions


PROJECT DETAIL PAGE
Access: Click Project Name/ID from Projects list
Available Tabs:

Tasks (default)
Members
Budget
Milestones
Baseline

TASKS TAB
Purpose: Plan, track, and manage project tasks
Information Displayed:

Task ID, Task Name
Estimated Hours, Budget
Priority, Assigned To
Start Date, End Date, Status
Budget Month, Created By

How to Add a Task:

Click "Add Task" button
Fill in required fields:

Task Name (mandatory)
Estimated Hours, Assigned To
Budget & Currency, Budget Month
Start/End Dates, Description
Priority (Low/Medium/High)
Status (Active/In Progress/Completed)


Click Save

Role-Based Task Actions:
Normal User:

View tasks
Add new tasks
Edit tasks
Raise task extension/change request
❌ Cannot delete tasks

Manager:

View, add, edit, delete tasks
Approve/manage task requests

Admin:

Full access, no restrictions

Raise Task Request (for locked tasks):

Click "Raise Request" for locked task
Fill in:

Request Title (mandatory)
Reason for Delay (mandatory)
Proposed New End Date (mandatory)
Optional document upload


Submit request


MEMBERS TAB
Purpose: Manage project team assignments and billing rates
Information Displayed:

Member Name (with avatar)
Labour Category
Employee Billing Rate (hourly)
Client Billing Rate (hourly)
Assigned By
Status (Active/Inactive/Pending)

Role-Based Access:
Normal User:

View all project members
Read-only mode
Cannot add, edit, or remove members

Manager:

View all members
Add new members
Edit labour category and billing rates
Remove members

Admin:

Full unrestricted access
Bulk member removal
Modify all configurations

How to Add a Member:

Click "Add Member" button (Manager/Admin)
Fill in required fields:

Employee (mandatory)
Full Name (auto-populated)
Email (auto-populated)
Labour Category (mandatory)
Status, Currency, Billing Rates


Click Save

Member Status Types:

Active: Can log time
Inactive: Cannot log time
Pending: Awaiting activation


BUDGET TAB
Purpose: Track project financial performance using Earned Value Management (EVM)
Access Control:

Normal User: Tab NOT visible
Manager/Admin: Tab visible with full access

What is EVM?
Earned Value Management uses three key metrics:

PV (Planned Value): Budgeted cost of planned work
EV (Earned Value): Budgeted cost of completed work
AC (Actual Cost): Actual cost incurred

Information Displayed (Monthly):

Month
Planned Hours & Budget (PV)
Actual Hours & Cost (AC)
Earned Value (EV)
Schedule Variance (SV) = EV - PV
Cost Variance (CV) = EV - AC

Summary Cards:

Total Planned Budget
Total Actual Cost
Total Earned Value

Expandable Milestones:

Monthly rows expand to show associated milestones
Links budget allocation with delivery milestones

How to Add Monthly Budget:

Click "Add Monthly Budget" (Manager/Admin)
Fill in:

Month (mandatory)
Planned Hours (mandatory)
Planned Budget/PV (mandatory)
Associated Milestones (optional)
Notes (optional)


Click Save

Variance Indicators:

Green: Favorable variance
Red: Unfavorable variance


MILESTONES TAB
Purpose: Define and track major project delivery checkpoints
What are Milestones?
Key phases or outcomes in the project lifecycle (e.g., Design Phase, Development Phase, Testing Phase)
Role-Based Access:
Normal User:

View milestones (read-only)
View milestone details
View associated tasks
Cannot create, edit, or delete

Manager:

Create milestones
View milestone details
Assign tasks to milestones
Track timelines and status

Admin:

Full unrestricted access

Milestone Display:
Each milestone shows:

Milestone Number and Name
Start Date - End Date
Status badge (Active/Completed/Not Started/On Hold)
Task table with:

Task ID, Task Name
Planned Hours
Assigned Member
Carried Over status



How to Create a Milestone:

Click "Add Milestone" button (Manager/Admin)
Fill in required fields:

Milestone Name (mandatory)
Start Date (mandatory)
End Date (mandatory)
Tasks (optional, multi-select)


Click Save


BASELINE TAB
Purpose: Freeze approved project plan for performance measurement
What is a Baseline?
A snapshot of planned scope, effort, and cost at a specific point in time, used as reference for:

Schedule tracking
Cost tracking
Earned Value Management
Change control and governance

Access Control:

Normal User: Tab NOT visible
Manager: Can create baseline and view data
Admin: Full access, can approve changes

How to Create a Baseline:

Click "Create Baseline" button (Manager/Admin)
Fill in:

Baseline Name (mandatory)
Notes (optional)


System automatically captures all current tasks with:

Planned Hours
Planned Cost
Start/End Dates


Click Save

Baseline Summary Shows:

Created On/By
Total Estimated Hours
Total Estimated Cost
Total Tasks
Read-only task table

Baseline Change Request:
Cannot directly modify approved baseline. Instead:

Click "Raise Baseline Change Request"
Fill in:

Request Title (mandatory)
Requested Changes (mandatory)
Reason (mandatory)
Evidence Upload (optional)


Submit for approval

Governance Rules:

Only one active baseline for comparison
Historical baselines preserved for audit
All changes require approval
Direct edits not allowed


CUSTOMERS MODULE
Purpose: Manage customer master data
Information Displayed:

Customer ID
Customer Name
Industry/Category
Contact Person
Email, Phone
Status (Active/Inactive/On Hold)
Created On

Role-Based Access:
Normal User:

View customers only
Cannot add, edit, or delete
Action buttons hidden

Manager:

View, add, edit, delete customers
Bulk actions supported
Full module access with permissions

Admin:

Full unrestricted access
Export all data
Manage categories

How to Add a Customer:

Click "Add Customer" button (Manager/Admin)
Fill in required fields:

Customer Name (mandatory)
Email, Phone, Website (optional)
Category/Industry, Status
Complete Address Information


Click Save

Navigation:

Click Customer ID/Name to open Customer Detail page


CUSTOMER DETAIL PAGE
Access: Click Customer Name/ID from Customers list
Available Tabs:

Contacts (default)
Projects

CONTACTS TAB
Purpose: Manage customer-specific contact persons
Information Displayed:

Contact Name
Email, Phone Number
Designation
Status
Created On
Primary badge (if applicable)

Role-Based Access:
Normal User:

View contacts only
No add, edit, or delete

Manager:

View, add, edit, delete contacts
Export contacts
Set primary contacts

Admin:

Full access

How to Add a Contact:

Click "Add Contact" button (Manager/Admin)
Fill in required fields:

First Name (mandatory)
Last Name (mandatory)
Official Email (mandatory)
Phone, Designation (optional)
Address Information (optional)


Click Save

Primary Contact:

One contact can be marked as primary
Set during edit mode


PROJECTS TAB
Purpose: View all projects associated with specific customer
Information Displayed:

Project ID, Project Name
Contact, Status
Start Date, End Date
Created By

Role-Based Access: Same as main Projects module
How to Create Project from Customer:

Click "Add Project" button (Manager/Admin)
Client field is auto-populated with current customer
Fill remaining project details
Click Save

Navigation:

Click Project ID/Name to open full Project Detail page


REPORTS MODULE
Purpose: Comprehensive analytics and insights
Available Report Tabs (role-based):

Employee (for all users)
Manager (for managers)
Admin (for admins)

Export: Click "Export PDF" to download current report view

EMPLOYEE REPORT
Access: All users (see only own data)
Sub-Tabs:
1. Overview

KPI Cards showing:

Total Tasks
Completed Tasks
Pending Tasks
Overall Productivity Score


S-Curve Chart showing:

Planned Value (PV)
Earned Value (EV)
Actual Cost (AC)
Progress over time



2. My Task Performance

Interactive charts showing task distribution by status
Time-based performance trends
Detailed task list/matrix with:

Task Name, Project, Status
Start/End Dates
Estimated vs Actual Hours


Filtering by status or date range

3. My Productivity Score

Productivity metrics breakdown
Hours analysis (logged vs expected)
Efficiency trends over time

Global Filters:

Frequency: Daily, Weekly, Monthly
Date Selection: Specific month or range


MANAGER REPORT
Access: Managers (see team/project data)
Sub-Tabs:
1. Project Dashboard

EVM Metrics Cards:

SPI (Schedule Performance Index)
CPI (Cost Performance Index)
SV (Schedule Variance)
CV (Cost Variance)


Budget Metrics:

BAC (Budget at Completion)
EAC (Estimate at Completion)
ETC (Estimate to Complete)
VAC (Variance at Completion)


Task Summary: Total, Completed, In-Progress, Not-Started
Team Utilization percentage

2. Task Status Matrix

Charts showing:

Task count by status
Task risk distribution (Normal/Warning/Critical)


Detailed matrix for identifying bottlenecks

3. Monthly Budget

Budget Cards:

Monthly Budget
MTD Spent (Month-to-Date)
Remaining Budget
Projected Spend


Burn Rate Analysis:

Average Daily Burn
Target Daily Burn


Cumulative spend vs budget charts

4. Member Status Matrix

Member performance cards showing:

Assigned Tasks
Completed Tasks
Hours Logged
Productivity/Efficiency ratings


Performance overview charts


ADMIN REPORT
Access: Admins (organization-wide view)
Sub-Tabs:
1. Projects Overview

Portfolio Metrics Cards:

Total Budget
Total Spent
Average Health Score
Average SPI/CPI


Charts showing budget vs actual spending
Project list with key KPIs
Health cards with critical project alerts

2. Project Analysis
Select specific project for deep-dive:
a. Project Overview

Performance Cards (SV, CV, VAC, CPI/SPI)
Budget breakdown charts

b. Member Cost Analysis

Resource table showing:

Planned vs Actual Hours
Hourly Cost & Billing Rate
Efficiency metrics


Variance analysis
Member performance charts

c. Task Cost Analysis

Task breakdown showing:

Planned vs Actual Cost
Status and Schedule Adherence


Cost driver identification
Completion velocity charts

d. Monthly Budget Analysis

Monthly breakdown (allocated/actual/variance)
Burn rate analysis
Spend projections
Monthly budget visualization charts

Navigation:

Use project selector dropdown to switch between projects
Click projects in Overview table to auto-navigate to Analysis


ADMIN → LABOUR CATEGORY
Purpose: Manage roles and permissions
Access: Admin and authorized users only
Information Displayed:

Labour Category ID
Labour Category Name
Description
Users (count assigned)
Created By/On
Status

Role-Based Access:
Normal User:

Cannot access Admin module
Labour Category not visible

Manager/Authorized:

Access only if permission granted
View, create, edit labour categories
Delete if no users assigned
Cannot modify Super Admin role

Admin:

Full access
Create Normal and Admin categories
Edit any role (with system constraints)
Delete roles (with safety checks)

How to Create Labour Category:

Click "Create Labour Category" button
Select type:

Normal Category: Project-scoped roles
Admin Category: System-wide elevated permissions


Fill in:

Labour Category Name (mandatory)
Description (optional)
Copy Permissions From (optional)
Module Permissions (granular toggles)
Status


Click Save

Permissions Configuration:

Grouped by module
Granular permission toggles
Select All option per module
Individual enable/disable
CRUD permissions per module

Edit Rules:

Cannot edit own role
Cannot edit Super Admin role
System tracks only changed fields
Partial updates to backend

Delete Rules:

Cannot delete Super Admin
Cannot delete if users assigned
Confirmation required
Automatic table refresh


ADMIN → USERS
Purpose: Manage system users and administration accounts
Access: Admin and authorized users only
Information Displayed:

User ID, Username
Linked Employee
Status (Active/Inactive/Pending)
Type (User/Administration)
Role
Created By/At
Updated By/At

Role-Based Access:
Normal User:

Cannot access Admin module
Users Management not visible

Manager/Authorized:

Access only if permission granted
View, create, edit, delete users (permission-based)
UI actions dynamically enabled

Admin:

Full access
Create Users and Administration accounts
Edit/delete any user
Bulk operations
Export data

How to Create User:

Click "Add User" button
Fill in sections:

Personal Information:

First Name (mandatory)
Last Name (mandatory)

Contact Information:

Official Email (mandatory)
Personal Email (optional)
Mobile Number with country code (mandatory)
Office Phone (optional)

Employment Details:

Designation (mandatory)
Employment Status


Click Save

How to Create Administration:

Click "Add Administration" button
Fill same fields as User
Additionally assign Labour Category
Click Save

Key Differences:

Administration accounts have Labour Categories
Used for system-level responsibilities
Shown distinctly in Type column

Edit/Delete:

Edit: One record at a time, validated
Delete: Single or bulk, requires confirmation

Column Management:

Dynamic show/hide columns
Column visibility persists


3. COMMON PATTERNS
View, Edit, Delete Actions
These actions work consistently across all modules:
VIEW

Opens record in read-only mode
All fields disabled
No submit button
Used for audit/verification
Available to all roles (if assigned)

EDIT

Opens form with pre-filled data
Only editable fields enabled
Submit button enabled only if changes detected
Only changed fields sent to backend
Validation enforced
Available to Manager/Admin (permission-based)

DELETE

Select records using checkboxes
Click Delete button
Confirmation dialog appears
Records deleted on confirmation
Table auto-refreshes
Safety rules apply (protected records, dependencies)
Available to Manager/Admin (permission-based)

Modules Using This Pattern:
Projects, Tasks, Members, Customers, Contacts, Labour Category, Users

4. KEY CONCEPTS & DEFINITIONS
Earned Value Management (EVM)
Used in Budget tracking and Reports
Key Metrics:

PV (Planned Value): Budgeted cost of work scheduled
EV (Earned Value): Budgeted cost of work performed
AC (Actual Cost): Actual cost of work performed
SV (Schedule Variance): EV - PV (positive = ahead of schedule)
CV (Cost Variance): EV - AC (positive = under budget)
SPI (Schedule Performance Index): EV / PV (>1 = ahead)
CPI (Cost Performance Index): EV / AC (>1 = under budget)
BAC (Budget at Completion): Total planned budget
EAC (Estimate at Completion): Projected final cost
ETC (Estimate to Complete): Remaining cost estimate
VAC (Variance at Completion): BAC - EAC (surplus/deficit)

Labour Category
A role definition that includes:

Role name (e.g., Developer, Manager, Admin)
Module access permissions
Action permissions (Create, Read, Update, Delete)
Billing rates (hourly cost and client rate)

Baseline
A frozen snapshot of the project plan including:

All tasks with planned hours and costs
Planned start and end dates
Approved budget
Used as reference point for performance measurement
Cannot be directly edited (requires change request)

Milestone
A major project checkpoint representing:

Key phase or outcome (e.g., Design Complete, Testing Phase)
Start and end dates
Associated tasks
Status tracking

Project Status Types

Active: Currently in progress
Completed: Finished
On Hold: Temporarily paused

Task Status Types

Active: Can be worked on
In Progress: Currently being worked on
Completed: Finished
Locked: Cannot be modified (requires change request)

Timesheet Entry Status

Draft: Editable, not submitted
Submitted: Submitted but approval not raised
Pending: Raised for approval, read-only
Approved: Approved by manager
Rejected: Returned for correction, editable


5. FREQUENTLY ASKED QUESTIONS
Time Tracking
Q: How do I log my time?
A: You can log time in two ways:

Use Week or Day view grid to enter hours directly
Click "Add Timesheet" button and fill the form

Q: Can I edit my submitted timesheet?
A: Only if it's in "Draft" or "Rejected" status. Pending and Approved entries are locked.
Q: What happens after I submit my timesheet?
A: After submitting, you need to click "Raise Approval" to send it to your manager for review.
Q: How do I submit time for multiple days?
A: Use Week View to see Monday-Friday grid and enter hours for multiple days at once.
Q: My timesheet was rejected. What do I do?
A: Rejected entries become editable again. Make corrections and resubmit for approval.
Projects
Q: How do I view project details?
A: Click on the Project Name or Project ID in the Projects list to open the Project Detail page.
Q: Can I create a new project?
A: Only if you're a Manager or Admin with appropriate permissions. Normal users cannot create projects.
Q: What tabs are available in Project Detail?
A: Tasks, Members, Budget (Manager/Admin), Milestones, and Baseline (Manager/Admin).
Q: How do I add team members to a project?
A: Go to Project Detail → Members tab → Click "Add Member" (Manager/Admin only).
Tasks
Q: How do I raise a task extension request?
A: If a task is locked, click "Raise Request," fill in the request title, reason for delay, and proposed new end date, then submit.
Q: Can I delete a task?
A: Normal users cannot delete tasks. Only Managers and Admins can delete tasks based on permissions.
Q: How do I assign a task to someone?
A: When creating or editing a task, select the team member from the "Assigned To" dropdown.
Approvals
Q: Where do I approve timesheets?
A: Go to Approvals module → Timesheet Approvals tab. Select entries and click Approve or Reject (Manager/Admin only).
Q: Can I approve multiple timesheets at once?
A: Yes, select multiple entries using checkboxes and click Approve or Reject.
Q: I'm a normal user. Why can't I see the Approvals module?
A: Normal users can see Approvals but only to view their own submission status. They cannot approve or reject.
Budget & EVM
Q: What is Earned Value Management?
A: EVM is a method to measure project performance by comparing planned work (PV), completed work value (EV), and actual cost (AC).
Q: Why can't I see the Budget tab?
A: The Budget tab is only visible to Managers and Admins. Normal users cannot access budget information.
Q: What does green/red variance mean?
A: Green indicates favorable variance (ahead of schedule or under budget). Red indicates unfavorable variance.
Q: How is productivity score calculated?
A: Productivity score is calculated based on completed work (EV) compared to planned work and actual hours logged.
Baseline
Q: What is a project baseline?
A: A baseline is a frozen snapshot of your project plan used as a reference point to measure performance.
Q: Can I edit a baseline after creating it?
A: No, baselines cannot be directly edited. You must raise a Baseline Change Request that requires approval.
Q: When should I create a baseline?
A: Create a baseline after your project plan is approved and before work begins. This becomes your reference for tracking.
Reports
Q: How do I export a report?
A: Click the "Export PDF" button at the top of the Reports page to download the current view.
Q: Can I see my team's performance?
A: Yes, if you're a Manager. Go to Reports → Manager tab to see team performance, task status, and budget tracking.
Q: What reports can I see as a normal user?
A: Normal users can access the Employee tab showing their own tasks, productivity score, and performance overview.
Administration
Q: How do I create a new user?
A: Go to Admin → Users → Click "Add User" → Fill in personal, contact, and employment details → Save (Admin only).
Q: What's the difference between User and Administration?
A: Users are regular employees. Administration accounts have elevated system-level permissions defined by Labour Categories.
Q: How do I change user permissions?
A: Go to Admin → Labour Category → Edit the role → Modify module permissions → Save (Admin only).
Q: Can I delete a Labour Category that has users?
A: No, you cannot delete a Labour Category if users are still assigned to it. Reassign users first.
General
Q: What does "permission-based" mean?
A: Features and actions are shown or hidden based on your assigned role and permissions. You only see what you're allowed to access.
Q: How do I know my role?
A: Your role (Employee, Manager, Admin) determines what you can see and do. Contact your administrator if unsure.
Q: Can I see other people's data?
A: Normal users see only their own data. Managers see their team's data. Admins see all data.
Q: What do I do if a feature is missing?
A: Check your role and permissions. If you need access, contact your administrator to grant appropriate permissions.
Q: How do I provide feedback?
A: Use the thumbs down button below responses or contact your system administrator.

6. NAVIGATION SHORTCUTS
Quick Access Paths:
To log time:
Dashboard → Quick Actions → Log Time
OR
Left Menu → Track
To submit timesheet:
Track → Enter hours → Submit Timesheet → Raise Approval
To approve timesheets:
Approvals → Timesheet Approvals → Select entries → Approve
To view project details:
Projects → Click Project Name
To add a task:
Projects → Click Project Name → Tasks tab → Add Task
To view reports:
Left Menu → Reports → Select appropriate tab (Employee/Manager/Admin)
To manage users (Admin):
Admin → Users → Add User/Administration
To manage roles (Admin):
Admin → Labour Category → Create Labour Category

7. TROUBLESHOOTING TIPS
Issue: Can't see a module or feature

Check your user role and permissions
Contact administrator for access

Issue: Can't edit a timesheet entry

Check entry status (only Draft and Rejected are editable)
Pending and Approved entries are locked

Issue: Delete button is not visibleContinue10:35
You may not have delete permissions
Check if you're selecting records

Issue: Budget tab is not showing

Budget tab is only for Managers/Admins
Normal users cannot access it

Issue: Can't create a baseline

Baseline tab is only for Managers/Admins
Ensure you have appropriate permissions

Issue: Changes not saving

Check for validation errors (mandatory fields)
Ensure internet connection is stable
Check for error messages/toasts

Issue: Can't find a project

Normal users see only assigned projects
Use filters to search
Contact administrator if project should be visible


8. BEST PRACTICES
Time Tracking

Log time daily for accuracy
Submit timesheets weekly
Add descriptions for clarity
Use tags for categorization
Attach supporting documents when needed

Project Management

Create detailed task descriptions
Set realistic estimated hours
Assign clear ownership
Track milestones regularly
Create baseline before starting work

Budget Management

Review EVM metrics weekly
Monitor burn rate
Address red variances immediately
Update actuals promptly

Approvals

Review and approve timesheets promptly
Provide clear rejection reasons
Use bulk actions for efficiency

Reporting

Export reports regularly for records
Review productivity trends monthly
Share insights with team
Use reports for planning


9. SYSTEM BEHAVIOR NOTES

Auto-save: Most forms auto-save drafts
Real-time updates: Dashboard and summary cards update automatically
Read-only enforcement: Locked entries cannot be modified
Confirmation dialogs: Critical actions require confirmation
Toast notifications: Success/error messages appear as toasts
Pagination: Large lists are paginated for performance
Filtering: Column-level filters available on most tables
Export: Most modules support data export
Responsive: Interface adapts to screen size
Audit trail: Actions are logged with user and timestamp


10. CHATBOT CONVERSATION TIPS
When answering user questions:

Identify user role first - Access and features depend on role
Be specific about permissions - Clearly state what each role can/cannot do
Provide step-by-step instructions - Users appreciate clear guidance
Mention alternatives - If a user lacks permission, suggest who can help
Reference related features - Help users discover connected functionality
Use consistent terminology - Match terms used in the application
Clarify status meanings - Many features have status-based behavior
Explain EVM concepts simply - Budget tracking uses specialized terms
Direct to appropriate tabs/modules - Guide clear navigation paths
Acknowledge limitations - Be honest about role-based restrictions


11. GLOSSARY OF TERMS
AC (Actual Cost): Real money spent on completed work
BAC (Budget at Completion): Total approved project budget
Baseline: Approved frozen project plan snapshot
CPI (Cost Performance Index): Cost efficiency ratio
CV (Cost Variance): Budget surplus or deficit
EAC (Estimate at Completion): Projected final total cost
ETC (Estimate to Complete): Estimated remaining cost
EV (Earned Value): Value of completed work
EVM: Earned Value Management methodology
Labour Category: Role definition with permissions
Milestone: Major project delivery checkpoint
PV (Planned Value): Budgeted cost for scheduled work
RBAC: Role-Based Access Control
SPI (Schedule Performance Index): Schedule efficiency ratio
SV (Schedule Variance): Schedule ahead/behind amount
Timesheet: Record of work hours logged
VAC (Variance at Completion): Final budget surplus/deficit
