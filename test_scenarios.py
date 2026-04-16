SCENARIOS = [
    {
        "id": 1,
        "intent": "Request time off for a family emergency",
        "key_facts": [
            "Need 3 days off starting tomorrow",
            "Mother hospitalized after a fall",
            "All urgent tasks delegated to Sarah Chen",
            "Reachable by email for critical matters",
        ],
        "tone": "Formal and respectful",
        "reference_email": (
            "Subject: Request for Emergency Leave – 3 Days Starting Tomorrow\n\n"
            "Dear [Manager],\n\n"
            "I am writing to request three days of emergency leave, beginning tomorrow, "
            "due to a family medical situation. My mother has been hospitalized following "
            "a fall, and I need to be with her during this time.\n\n"
            "To ensure continuity, I have delegated all urgent tasks to Sarah Chen, who "
            "is fully briefed on the current priorities. I will remain reachable by email "
            "should any critical matters arise that require my direct input.\n\n"
            "I appreciate your understanding and will keep you updated on my return date. "
            "Thank you for your support.\n\n"
            "Sincerely,\n[Your Name]"
        ),
    },
    {
        "id": 2,
        "intent": "Announce a company-wide policy change on remote work",
        "key_facts": [
            "Effective June 1st, hybrid schedule is mandatory",
            "Minimum 3 days in-office per week",
            "Exceptions available through HR on a case-by-case basis",
            "New booking system for desks launches May 15th",
        ],
        "tone": "Professional and neutral",
        "reference_email": (
            "Subject: Updated Remote Work Policy – Effective June 1st\n\n"
            "Dear Team,\n\n"
            "I am writing to inform you of an update to our remote work policy, effective "
            "June 1st. Moving forward, all employees will be required to follow a hybrid "
            "schedule with a minimum of three days per week in the office.\n\n"
            "We understand that individual circumstances vary. Employees who require "
            "accommodations may apply for exceptions through HR on a case-by-case basis.\n\n"
            "To support this transition, a new desk booking system will launch on May 15th. "
            "Further details and instructions on how to use the system will be shared in a "
            "follow-up communication.\n\n"
            "Thank you for your flexibility and cooperation as we implement this change.\n\n"
            "Best regards,\n[Your Name]"
        ),
    },
    {
        "id": 3,
        "intent": "Follow up with a potential client after a sales demo",
        "key_facts": [
            "Demo was held last Tuesday",
            "Client expressed interest in the enterprise plan",
            "Custom integration with Salesforce was their top priority",
            "Offering a 15% discount if they sign by end of month",
        ],
        "tone": "Friendly and persuasive",
        "reference_email": (
            "Subject: Great Connecting Last Tuesday – Next Steps for Your Enterprise Plan\n\n"
            "Hi [Client Name],\n\n"
            "Thank you so much for taking the time to meet with us last Tuesday! It was a "
            "pleasure walking you through our platform, and I was excited to hear about your "
            "team's interest in the enterprise plan.\n\n"
            "I completely understand that seamless Salesforce integration is your top priority, "
            "and I'm happy to confirm that our team can deliver a custom integration tailored "
            "to your workflows.\n\n"
            "I also wanted to let you know that we're currently offering a 15% discount for "
            "clients who sign up by the end of the month. It's a great opportunity to lock in "
            "the best rate while we get started on your custom setup.\n\n"
            "Would you be available for a quick call this week to discuss the next steps? I'd "
            "love to make this happen for your team.\n\n"
            "Looking forward to hearing from you!\n\n"
            "Best,\n[Your Name]"
        ),
    },
    {
        "id": 4,
        "intent": "Apologize to a customer for a shipping delay",
        "key_facts": [
            "Order #4892 was due last Friday",
            "Delay caused by warehouse flooding",
            "New delivery date is this Wednesday",
            "Offering 20% refund as compensation",
        ],
        "tone": "Empathetic and apologetic",
        "reference_email": (
            "Subject: Sincere Apologies for the Delay on Your Order #4892\n\n"
            "Dear [Customer Name],\n\n"
            "I sincerely apologize for the delay in delivering your order (#4892), which "
            "was originally scheduled to arrive last Friday. I understand how frustrating "
            "this must be, and I want to assure you that we take this matter seriously.\n\n"
            "Unfortunately, our warehouse experienced unexpected flooding, which disrupted "
            "our fulfillment operations. Your order has been prioritized and is now "
            "scheduled for delivery this Wednesday.\n\n"
            "As a gesture of our appreciation for your patience, we are issuing a 20% "
            "refund on your order. This will be processed automatically and should appear "
            "in your account within a few business days.\n\n"
            "We deeply value your business and are committed to making this right. Please "
            "don't hesitate to reach out if you have any questions or concerns.\n\n"
            "With sincere apologies,\n[Your Name]"
        ),
    },
    {
        "id": 5,
        "intent": "Invite stakeholders to a product launch event",
        "key_facts": [
            "Product: NexaFlow AI Analytics Platform",
            "Event date: September 18th at 2:00 PM EST",
            "Venue: Grand Ballroom, Marriott Marquis, NYC",
            "Live demo and networking reception to follow",
            "RSVP by September 5th",
        ],
        "tone": "Exciting and professional",
        "reference_email": (
            "Subject: You're Invited – NexaFlow AI Analytics Platform Launch Event\n\n"
            "Dear [Stakeholder Name],\n\n"
            "We are thrilled to invite you to the official launch of the NexaFlow AI "
            "Analytics Platform! After months of development, we are ready to unveil a "
            "product that we believe will transform how organizations leverage data.\n\n"
            "Event Details:\n"
            "- Date: September 18th, 2:00 PM EST\n"
            "- Venue: Grand Ballroom, Marriott Marquis, New York City\n"
            "- Highlights: Live product demo followed by a networking reception\n\n"
            "This is a unique opportunity to see the platform in action and connect with "
            "industry leaders and innovators.\n\n"
            "Please RSVP by September 5th to secure your spot. We would be honored to "
            "have you join us for this milestone event.\n\n"
            "We look forward to seeing you there!\n\n"
            "Warm regards,\n[Your Name]"
        ),
    },
    {
        "id": 6,
        "intent": "Reject a vendor proposal politely",
        "key_facts": [
            "Reviewed their proposal for IT managed services",
            "Pricing exceeds our allocated budget by 30%",
            "Decided to go with a competitor offering better SLA terms",
            "Open to reconsidering for future procurement cycles",
        ],
        "tone": "Polite and diplomatic",
        "reference_email": (
            "Subject: Regarding Your IT Managed Services Proposal\n\n"
            "Dear [Vendor Name],\n\n"
            "Thank you for submitting your proposal for IT managed services. We appreciate "
            "the time and effort your team invested in putting together a comprehensive "
            "offering.\n\n"
            "After careful evaluation, we have decided to move forward with another provider "
            "for this procurement cycle. While we were impressed by several aspects of your "
            "proposal, the pricing exceeded our allocated budget by approximately 30%, and "
            "the competing offer provided SLA terms that more closely aligned with our "
            "operational requirements.\n\n"
            "That said, we value the relationship with your organization and would be happy "
            "to reconsider your services in future procurement cycles.\n\n"
            "Thank you again for your interest, and we wish you continued success.\n\n"
            "Kind regards,\n[Your Name]"
        ),
    },
    {
        "id": 7,
        "intent": "Congratulate a colleague on their promotion",
        "key_facts": [
            "Promoted to Vice President of Engineering",
            "Has been with the company for 8 years",
            "Led the successful migration to cloud infrastructure",
            "Team grew from 12 to 45 engineers under their leadership",
        ],
        "tone": "Warm and celebratory",
        "reference_email": (
            "Subject: Congratulations on Your Well-Deserved Promotion!\n\n"
            "Dear [Colleague Name],\n\n"
            "I just heard the wonderful news – congratulations on your promotion to Vice "
            "President of Engineering! This is so well deserved, and I couldn't be happier "
            "for you.\n\n"
            "Over your eight years with the company, you've made an extraordinary impact. "
            "Leading the migration to cloud infrastructure was a game-changer for the "
            "organization, and growing the engineering team from 12 to 45 people speaks "
            "volumes about your leadership and vision.\n\n"
            "I have no doubt you'll continue to achieve great things in this new role. "
            "Here's to the next chapter!\n\n"
            "Warmest congratulations,\n[Your Name]"
        ),
    },
    {
        "id": 8,
        "intent": "Request urgent budget approval for a critical security fix",
        "key_facts": [
            "Vulnerability discovered in payment processing module",
            "Risk: potential exposure of 50,000 customer credit card records",
            "Fix requires $85,000 for emergency contractor engagement",
            "Must be patched within 72 hours to meet PCI compliance",
        ],
        "tone": "Urgent and direct",
        "reference_email": (
            "Subject: URGENT: Budget Approval Needed – Critical Security Vulnerability\n\n"
            "Dear [Approver],\n\n"
            "I am escalating a critical security issue that requires immediate budget "
            "approval. A vulnerability has been discovered in our payment processing module "
            "that could potentially expose the credit card records of 50,000 customers.\n\n"
            "To remediate this, we need to engage an emergency security contractor at a cost "
            "of $85,000. The patch must be deployed within 72 hours to maintain our PCI "
            "compliance standing.\n\n"
            "I strongly recommend we approve this expenditure immediately. The financial and "
            "reputational risk of inaction far outweighs the remediation cost.\n\n"
            "Please confirm approval at your earliest opportunity so we can begin work today.\n\n"
            "Regards,\n[Your Name]"
        ),
    },
    {
        "id": 9,
        "intent": "Welcome a new team member and share onboarding info",
        "key_facts": [
            "New hire: Alex Rivera, joining as Senior Data Analyst",
            "Start date: Monday, October 7th",
            "Buddy/mentor: Priya Sharma",
            "First-week schedule includes orientation, IT setup, and team lunch on Wednesday",
        ],
        "tone": "Friendly and welcoming",
        "reference_email": (
            "Subject: Welcome to the Team, Alex!\n\n"
            "Hi Alex,\n\n"
            "We are so excited to welcome you to the team as our new Senior Data Analyst! "
            "Your start date is Monday, October 7th, and we have a great first week lined "
            "up for you.\n\n"
            "Here's a quick overview of what to expect:\n"
            "- Monday: Company orientation and IT setup to get you all the access you need\n"
            "- Wednesday: Team lunch so you can meet everyone in a relaxed setting\n"
            "- Throughout the week: Onboarding sessions to get you up to speed\n\n"
            "Your onboarding buddy will be Priya Sharma. She'll be your go-to person for "
            "any questions, from navigating the office to understanding our workflows. "
            "Don't hesitate to reach out to her anytime.\n\n"
            "We're thrilled to have you on board and can't wait to see the amazing things "
            "you'll accomplish here!\n\n"
            "Cheers,\n[Your Name]"
        ),
    },
    {
        "id": 10,
        "intent": "Inform the board about a data breach incident",
        "key_facts": [
            "Breach detected on March 3rd at 11:42 PM",
            "Unauthorized access to employee HR records (SSN, addresses)",
            "Approximately 2,300 records affected",
            "Forensic investigation underway with CrowdStrike",
            "Affected employees will be notified within 48 hours",
        ],
        "tone": "Serious and transparent",
        "reference_email": (
            "Subject: Data Breach Incident Report – Immediate Board Notification\n\n"
            "Dear Board Members,\n\n"
            "I am writing to inform you of a data security incident that requires your "
            "immediate attention. On March 3rd at 11:42 PM, our security operations team "
            "detected unauthorized access to our employee HR records system.\n\n"
            "Preliminary findings indicate that approximately 2,300 employee records were "
            "compromised, including Social Security numbers and home addresses. We have "
            "engaged CrowdStrike to conduct a full forensic investigation, which is "
            "currently underway.\n\n"
            "Our immediate response plan includes:\n"
            "- Notifying all affected employees within 48 hours\n"
            "- Providing complimentary identity monitoring services\n"
            "- Implementing additional security controls to prevent recurrence\n\n"
            "I will provide a detailed briefing with CrowdStrike's preliminary findings "
            "as soon as they are available. In the meantime, I am available to address any "
            "questions or concerns.\n\n"
            "Respectfully,\n[Your Name]"
        ),
    },
]
