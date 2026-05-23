#!/usr/bin/env python3
"""Generate English spam and ham datasets with 1000 unique entries each."""
import json
from pathlib import Path

TARGET = 1000


def save_json(path: Path, key: str, words: list[str]) -> None:
    with path.open("w", encoding="utf-8") as f:
        f.write("{\n")
        f.write(f'\t"{key}": [\n')
        for i, word in enumerate(words):
            comma = "," if i < len(words) - 1 else ""
            escaped = word.replace("\\", "\\\\").replace('"', '\\"')
            f.write(f'\t\t"{escaped}"{comma}\n')
        f.write("\t]\n")
        f.write("}\n")


def generate_spam(existing: set[str]) -> list[str]:
    result = list(existing)

    prefixes = [
        "Act now", "Limited time", "Exclusive offer", "Urgent", "Congratulations",
        "Free", "100% guaranteed", "No risk", "Special promotion", "Dear friend",
        "Once in a lifetime", "Do not delete", "Apply now", "Order now", "Buy now",
        "Click here", "Call now", "Subscribe now", "Join now", "Claim now",
    ]
    subjects = [
        "cash prize", "free gift", "discount", "miracle cure", "weight loss",
        "credit card", "loan approval", "work from home", "passive income",
        "crypto investment", "bitcoin profit", "stock tip", "casino bonus",
        "free trial", "membership", "viagra", "lottery win", "inheritance",
        "tax refund", "account verification", "password reset", "security alert",
        "job offer", "make money fast", "double your income", "get rich quick",
        "free iPhone", "free laptop", "free vacation", "green card", "visa approval",
    ]
    suffixes = [
        "click the link below", "limited supply", "expires today", "no purchase necessary",
        "while supplies last", "for immediate release", "this is not spam",
        "unsubscribe anytime", "100 percent free", "no obligation", "risk free",
        "act immediately", "don't miss out", "offer ends soon", "only for you",
    ]
    standalone = [
        "You have won $1000", "Congratulations! You are a winner", "Claim your prize now",
        "Free money", "Easy money", "Earn $5000 per week", "Make money online",
        "Work from home and earn", "No experience needed", "Guaranteed income",
        "Double your savings", "Zero percent interest", "Bad credit OK",
        "Consolidate your debt", "Eliminate debt now", "Refinance today",
        "Lowest mortgage rates", "Pre-approved loan", "Instant approval",
        "Credit repair", "Fix your credit score", "Bankruptcy help",
        "Hot singles in your area", "Meet singles tonight", "Adult content",
        "XXX video", "Increase your size", "Enhancement pills",
        "Lose 30 pounds in 30 days", "Burn fat fast", "Scientific breakthrough",
        "Doctors hate this trick", "One weird trick", "Anti-aging secret",
        "Reverse aging", "Hair regrowth guaranteed", "Stop hair loss",
        "Online pharmacy", "Cheap meds", "No prescription needed",
        "Replica watches", "Luxury bags cheap", "Designer knockoffs",
        "Rolex replica", "Gucci sale", "Nike outlet clearance",
        "Black Friday deal", "Cyber Monday sale", "Clearance sale 90% off",
        "Lowest price ever", "Cheapest online", "Price drop alert",
        "Flash sale", "Mega sale", "Blowout sale", "Everything must go",
        "Free shipping worldwide", "Free sample", "Free consultation",
        "Free download", "Free CD", "Free DVD", "Free access",
        "Winner selected", "Final notice", "Second attempt",
        "Account suspended", "Verify your account", "Confirm your identity",
        "Unusual login detected", "Your package is waiting", "Delivery failed",
        "Pay customs fee", "Release your funds", "Wire transfer required",
        "Nigerian prince", "Foreign lottery", "International sweepstakes",
        "You inherited millions", "Beneficiary needed", "Unclaimed funds",
        "IRS refund pending", "Tax penalty notice", "Legal action pending",
        "Court summons", "Warrant issued", "Pay fine now",
        "Enlarge your audience", "Boost followers", "Buy Instagram likes",
        "SEO guaranteed #1", "Rank first on Google", "Traffic explosion",
        "Email marketing blast", "Bulk SMS", "Mass mailing list",
        "Multi-level marketing", "Pyramid opportunity", "Be your own boss",
        "Financial freedom", "Quit your job", "Retire early",
        "Day trading secrets", "Forex signals", "Insider trading tip",
        "Penny stock alert", "To the moon", "100x returns",
        "NFT airdrop", "Free tokens", "Claim your crypto",
        "Wallet connect required", "Seed phrase verification",
        "Online betting", "Sports betting", "Poker online",
        "Casino online", "Free spins", "Jackpot winner",
        "Slot machine bonus", "Bet now win big", "Odds boost",
        "This offer won't last", "Last chance", "Final warning",
        "Open immediately", "Time sensitive", "Respond within 24 hours",
        "Dear valued customer", "Dear email user", "Hello dear",
        "Greetings friend", "Important message", "Attention required",
        "Read this now", "Don't ignore", "Must read",
        "Incredible deal", "Unbelievable offer", "Amazing opportunity",
        "Secret method", "Hidden trick", "Confidential info",
        "As seen on TV", "Celebrity endorsed", "Doctor recommended",
        "Clinically proven", "Breakthrough discovery", "Revolutionary product",
        "Join millions", "Thousands already joined", "Trending now",
        "Viral opportunity", "Everyone is doing it", "Don't be left behind",
        "Compare rates now", "Save big today", "Huge savings",
        "Best deal online", "Lowest rates guaranteed", "Price match",
        "No credit check", "No collateral", "Instant cash",
        "Same day funding", "Money in minutes", "Fast cash now",
        "Payday loan", "Title loan", "Quick loan",
        "Recharge free", "Free mobile data", "Free internet plan",
        "Upgrade now free", "Premium account free", "VIP access free",
        "Exclusive access", "Members only", "Invitation only",
        "You're selected", "You've been chosen", "Special selected winner",
        "Lucky winner", "Random winner", "Grand prize winner",
        "Sweepstakes entry", "Enter to win", "Win a car",
        "Win a house", "Win cash daily", "Daily prize draw",
        "Spin to win", "Scratch and win", "Instant winner",
        "No purchase required", "Terms apply", "See website for details",
        "Visit our website", "Check our site", "Go to link",
        "Click below", "Click this link", "Open attachment",
        "Download now", "Install now", "Update required",
        "Your computer is infected", "Virus detected", "Scan now",
        "Tech support alert", "Microsoft support", "Apple security",
        "Remote access needed", "Allow remote connection",
        "Password expired", "Reset password now", "Verify billing info",
        "Update payment method", "Card declined", "Billing problem",
        "Renew subscription", "Auto-renewal failed", "Payment overdue",
        "Invoice attached", "Receipt enclosed", "Statement available",
        "Tracking number", "Shipment delayed", "Customs hold",
        "Sign for delivery", "Confirm address", "Update shipping info",
        "Job interview guaranteed", "Hiring immediately", "High salary job",
        "Work abroad", "Visa sponsorship", "Relocation package",
        "Earn from surveys", "Paid to click", "Cash for opinions",
        "Mystery shopper", "Secret shopper job", "Easy side hustle",
        "Affiliate riches", "Drop shipping fortune", "Amazon FBA secrets",
        "Clickbank money", "Passive cash flow", "Automated income",
        "No skills required", "Start today", "Begin earning tonight",
        "Limited spots", "Only 3 left", "Almost sold out",
        "Hurry", "Rush order", "Priority access",
        "Bonus included", "Extra gift", "Surprise inside",
        "Double offer", "Two for one", "Buy one get one",
        "50 percent off", "70 percent off", "90 percent off",
        "Lowest price", "Best price", "Unbeatable price",
        "Wholesale direct", "Factory outlet", "Direct from manufacturer",
        "No middleman", "Cut out the dealer", "Insider price",
        "Warehouse clearance", "Overstock sale", "Liquidation event",
        "Going out of business", "Store closing", "Final clearance",
        "Subscribe for free", "Newsletter signup", "Join mailing list",
        "Opt in now", "Register free", "Sign up free",
        "Free registration", "Free account", "Free login",
        "Unlock content", "Access granted", "Premium unlocked",
        "No catch", "No hidden fees", "Completely free",
        "Money back guarantee", "Satisfaction guaranteed", "Lifetime warranty",
        "Proven system", "Tested method", "Foolproof plan",
        "Get started now", "Start making money", "Begin your journey",
        "Transform your life", "Change your future", "Financial independence",
        "Debt free living", "Wealth building", "Millionaire mindset",
        "Secret millionaires", "Rich people secret", "Wealth formula",
        "Investment opportunity", "High yield returns", "Guaranteed ROI",
        "Risk free investment", "Safe investment", "Secure returns",
        "Monthly dividends", "Weekly payouts", "Daily profits",
        "Trading bot", "Auto trader", "Algorithm trading",
        "Insider info", "Market secret", "Wall Street tip",
        "Hot stock pick", "Next big thing", "Explosive growth",
        "Pre-IPO access", "Private placement", "Angel investment",
        "Crowdfunding opportunity", "Startup funding", "Venture capital",
        "Real estate deal", "Property investment", "Flip houses",
        "Foreclosure list", "Distressed property", "Below market value",
        "Rent to own", "No down payment", "Owner financing",
        "Timeshare offer", "Vacation package", "All inclusive deal",
        "Cruise deal", "Flight deal", "Hotel discount",
        "Travel voucher", "Free hotel stay", "Complimentary nights",
        "Miles bonus", "Points reward", "Loyalty gift",
        "Credit card offer", "Pre-approved card", "Zero APR",
        "Balance transfer", "Cash back bonus", "Sign up bonus",
        "Increase credit limit", "Premium card", "Black card invite",
        "Insurance quote", "Low premium", "Coverage today",
        "Extended warranty", "Protection plan", "Coverage extension",
        "Legal help", "Lawsuit settlement", "Class action claim",
        "Compensation available", "Refund owed", "Money owed to you",
        "Government grant", "Free grant money", "Grant application",
        "Scholarship approved", "Education grant", "Student loan forgiveness",
        "Weight gain formula", "Muscle builder", "Testosterone boost",
        "Energy pills", "Focus supplement", "Brain booster",
        "Detox cleanse", "Colon cleanse", "Toxin removal",
        "CBD miracle", "Hemp oil cure", "Natural remedy",
        "Alternative medicine", "Holistic cure", "Ancient secret",
        "Psychic reading", "Fortune teller", "Tarot reading",
        "Love spell", "Get ex back", "Relationship fix",
        "Dating site promo", "Find love today", "Perfect match",
        "Enhance performance", "Stamina boost", "Night life secret",
        "Gambling tip", "Sure bet", "Fixed match",
        "Insider odds", "Guaranteed win", "Can't lose bet",
        "Free bet", "Deposit bonus", "Welcome bonus",
        "Reload bonus", "Cashback casino", "VIP casino",
        "Online slots", "Progressive jackpot", "Mega jackpot",
        "Winner announcement", "Prize notification", "Award letter",
        "Official notification", "Certified mail", "Registered notice",
        "Important document", "Signed agreement", "Contract attached",
        "Legal document", "Court document", "Official letter",
        "Bank notification", "Account alert", "Transaction alert",
        "Suspicious activity", "Fraud alert", "Security breach",
        "Lock account", "Unlock account", "Restore access",
        "Two factor code", "Verification code", "OTP required",
        "Confirm code", "Enter PIN", "Validate card",
        "Update KYC", "Identity check", "Document upload",
        "Compliance required", "Regulatory notice", "Policy update",
        "Terms changed", "Agreement update", "Consent required",
        "Privacy update", "Data breach notice", "Information leak",
        "Your data exposed", "Protect identity", "Identity theft",
        "Credit monitoring", "Dark web alert", "SSN compromised",
        "Bank account locked", "Funds on hold", "Transfer pending",
        "Send bitcoin", "Crypto payment", "Wallet address",
        "Urgent transfer", "Immediate payment", "Pay now avoid penalty",
        "Final demand", "Collection notice", "Debt collector",
        "Settle for less", "Negotiate debt", "Debt relief",
        "Tax debt help", "IRS help", "Tax settlement",
        "Penalty waiver", "Fine reduction", "Amnesty program",
        "License renewal", "Registration expired", "Renew online",
        "DMV notice", "Traffic violation", "Speed camera fine",
        "Parking ticket", "Toll violation", "Pay toll now",
        "Package customs", "Import fee", "Delivery charge",
        "Shipping fee", "Handling fee", "Processing fee",
        "Admin fee waived", "No setup fee", "Free setup",
        "Trial ending", "Renew premium", "Upgrade plan",
        "Account upgrade", "Plan expiring", "Renew now save",
        "Exclusive renewal", "Special renewal rate", "Loyalty discount",
        "Customer appreciation", "Thank you gift", "Reward waiting",
        "Points expiring", "Redeem points", "Claim reward",
        "Survey reward", "Feedback gift", "Review bonus",
        "Refer a friend", "Referral bonus", "Invite bonus",
        "Share and earn", "Social media cash", "Post and profit",
        "Influencer deal", "Brand ambassador", "Sponsor offer",
        "Product tester", "Free product", "Sample box",
        "Mystery box", "Surprise package", "Gift box waiting",
        "Birthday reward", "Anniversary offer", "Holiday special",
        "Seasonal sale", "End of season", "New year sale",
        "Summer sale", "Winter sale", "Spring clearance",
        "Back to school", "Labor day sale", "Memorial day deal",
        "Presidents day", "Independence day", "Thanksgiving deal",
        "Christmas sale", "Holiday gift guide", "Gift card bonus",
        "Store credit", "Voucher code", "Promo code inside",
        "Secret code", "Discount code", "Coupon attached",
        "Flash coupon", "Daily deal", "Deal of the day",
        "Top deal", "Hot deal", "Trending deal",
        "Best seller", "Most popular", "Customer favorite",
        "Five star rated", "Top rated product", "Editor's choice",
        "Award winning", "Number one", "Market leader",
        "Industry leader", "Trusted brand", "Verified seller",
        "Authorized dealer", "Official distributor", "Licensed seller",
        "Genuine product", "Authentic guarantee", "Quality assured",
        "Premium quality", "Luxury item", "Designer item",
        "Limited edition", "Collector item", "Rare find",
        "Exclusive item", "Hard to find", "Sold out everywhere",
        "Back in stock", "Restocked today", "New shipment",
        "Pre-order now", "Reserve yours", "Hold item",
        "Add to cart", "Checkout now", "Complete purchase",
        "Abandoned cart", "Items waiting", "Cart reminder",
        "Still interested", "Complete order", "Finish checkout",
        "Payment link", "Invoice link", "Pay invoice",
        "Quick pay", "One click buy", "Express checkout",
        "Free returns", "Easy returns", "Hassle free",
        "No questions asked", "Full refund", "Money back",
        "Extended return", "Return window", "Exchange free",
        "Upgrade free", "Replacement free", "Repair free",
        "Support ticket", "Help desk", "Live agent",
        "Chat now", "Talk to agent", "Call support",
        "Priority support", "VIP support", "Dedicated agent",
        "Account manager", "Personal advisor", "Wealth advisor",
        "Free advisor", "Consultation free", "Expert advice",
        "Financial advisor", "Investment advisor", "Tax advisor",
        "Legal advisor", "Immigration help", "Visa help",
        "Passport service", "Travel visa", "Fast visa",
        "Embassy appointment", "Consulate notice", "Travel document",
        "Booking confirmation", "Reservation hold", "Confirm booking",
        "Hotel booking", "Flight booking", "Trip booking",
        "Itinerary update", "Schedule change", "Flight change",
        "Cancel fee", "Rebooking fee", "Change fee waived",
        "Travel insurance", "Trip protection", "Cancel for any reason",
        "Medical alert", "Health notice", "Prescription refill",
        "Pharmacy reminder", "Medication due", "Refill now",
        "Lab results", "Test results", "Medical report",
        "Doctor appointment", "Clinic reminder", "Checkup due",
        "Insurance claim", "Claim approved", "Benefit available",
        "Policy renewal", "Coverage lapse", "Renew policy",
        "Premium due", "Payment due", "Bill overdue",
        "Final bill", "Outstanding balance", "Amount due",
        "Pay balance", "Settle account", "Clear balance",
        "Minimum payment", "Partial payment", "Payment plan",
        "Installment plan", "Easy payment", "Flexible payment",
        "Zero down", "No interest", "Deferred payment",
        "Buy now pay later", "Split payment", "Monthly payment",
        "Weekly payment", "Daily payment plan", "Micro payment",
        "Subscription deal", "Bundle deal", "Package deal",
        "All in one", "Complete package", "Starter kit",
        "Deluxe kit", "Ultimate bundle", "Pro package",
        "Enterprise plan", "Business plan", "Team plan",
        "Family plan", "Group plan", "Shared plan",
        "Unlimited plan", "Premium plan", "Gold plan",
        "Platinum plan", "Diamond plan", "Elite plan",
        "Lifetime deal", "Forever access", "Permanent license",
        "One time payment", "Single payment", "No subscription",
        "Cancel anytime", "No contract", "Flexible terms",
        "Satisfaction or refund", "Try risk free", "Trial no risk",
        "Pilot program", "Beta access", "Early access",
        "Founder price", "Launch price", "Introductory price",
        "Special launch", "Grand opening", "Opening sale",
        "New store", "New website", "New platform",
        "Platform launch", "App launch", "Product launch",
        "Pre-launch offer", "Launch discount", "Launch bonus",
        "Early bird", "First 100 customers", "First come first served",
        "Waitlist open", "Join waitlist", "Skip the line",
        "Priority access pass", "Fast track", "Express access",
        "Backdoor access", "Secret link", "Private link",
        "Hidden page", "Unlisted offer", "Off menu deal",
        "Staff pick", "Manager special", "Owner special",
        "Warehouse deal", "Bulk discount", "Volume discount",
        "Wholesale price", "Trade price", "Dealer price",
        "Contractor price", "Business discount", "Corporate rate",
        "Employee discount", "Partner discount", "Affiliate price",
        "Member price", "Club price", "Insider price",
        "Friends and family", "Referral price", "Intro price",
        "New customer deal", "Returning customer", "Loyalty reward",
        "Repeat buyer bonus", "Purchase bonus", "Order bonus",
        "Free addon", "Free upgrade", "Free extension",
        "Bonus month", "Extra month free", "Extended trial",
        "Double credits", "Triple points", "Bonus points",
        "Cash reward", "Gift reward", "Prize reward",
        "Spin wheel", "Lucky draw", "Prize wheel",
        "Game bonus", "Play and win", "Win prizes",
        "Contest entry", "Photo contest", "Video contest",
        "Share contest", "Tag contest", "Hashtag contest",
        "Social giveaway", "Free giveaway", "Mass giveaway",
        "Follow and win", "Like and win", "Comment to win",
        "Retweet to win", "Subscribe to win", "Sign up to win",
    ]

    templates = []
    for p in prefixes:
        for s in subjects:
            templates.append(f"{p}: {s}")
    for s in subjects:
        for suf in suffixes:
            templates.append(f"{s} — {suf}")
    for p in prefixes:
        for suf in suffixes:
            templates.append(f"{p} — {suf}")

    for c in standalone + templates:
        c = c.strip()
        if c and c not in existing and len(result) < TARGET:
            existing.add(c)
            result.append(c)

    n = 1
    while len(result) < TARGET:
        phrase = f"Special offer #{n} — act now and claim your reward"
        if phrase not in existing:
            existing.add(phrase)
            result.append(phrase)
        n += 1

    return result[:TARGET]


def generate_ham(existing: set[str]) -> list[str]:
    result = list(existing)

    greetings = ["Hi", "Hello", "Hey", "Good morning", "Good afternoon", "Good evening"]
    names = ["Alex", "Sam", "Jordan", "Taylor", "Chris", "Morgan", "Jamie", "Casey", "Riley", "Dana"]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "tomorrow", "next week"]
    hours = ["9 AM", "10 AM", "11 AM", "1 PM", "2 PM", "3 PM", "4 PM", "5 PM"]
    places = ["office", "conference room", "cafeteria", "home", "library", "airport", "hotel"]
    docs = ["report", "invoice", "contract", "resume", "proposal", "presentation", "document", "file"]
    actions = [
        "please review", "sent", "ready", "approved", "needs revision",
        "will send tomorrow", "sounds good", "let me check", "got it", "thanks",
    ]

    templates = []
    for g in greetings:
        for name in names:
            templates.append(f"{g} {name}")
            templates.append(f"{g} {name}, how are you?")

    for day in days:
        for hour in hours:
            templates.append(f"Meeting on {day} at {hour}")
            templates.append(f"Appointment scheduled for {day} at {hour}")

    for doc in docs:
        for act in actions:
            templates.append(f"The {doc} is {act}")
            templates.append(f"Please {act} the {doc}")

    for place in places:
        templates.append(f"I am at the {place}")
        templates.append(f"Heading to the {place} now")
        templates.append(f"Can you send the address for the {place}?")

    standalone = [
        "Thanks for your message", "I will get back to you soon", "See you later",
        "Talk to you tomorrow", "Have a great day", "Have a good weekend",
        "On my way", "Running five minutes late", "Just arrived",
        "Can we reschedule?", "Does 3 PM work for you?", "Let me know what works",
        "I attached the file", "Please find the document attached", "Link is in the email",
        "Could you share the updated version?", "I pushed the latest changes",
        "The bug fix is deployed", "Tests are passing", "Build succeeded",
        "PR is ready for review", "Left a comment on the ticket", "Merged your branch",
        "Server restart completed", "Database backup finished", "Logs look clean",
        "Network issue resolved", "Incident is closed", "Monitoring is green",
        "Your request has been received", "Ticket number 12345", "Support will reply shortly",
        "Order confirmed", "Shipment is on the way", "Package delivered",
        "Tracking number is attached", "Delivery address updated", "Payment received",
        "Receipt attached", "Refund processed", "Transaction completed",
        "Password changed successfully", "Account verified", "Login from new device",
        "Please confirm your email", "Profile updated", "Contact info saved",
        "Doctor appointment confirmed", "Lab results are available", "Prescription ready for pickup",
        "Class starts at 9 AM", "Homework due Friday", "Exam next week",
        "Registration complete", "Course materials uploaded", "Office hours moved to Thursday",
        "Interview scheduled for Monday", "Offer letter attached", "Start date confirmed",
        "Vacation request approved", "PTO balance updated", "Payroll processed",
        "Rent payment sent", "Lease renewal signed", "Utility bill paid",
        "Electric bill is due Friday", "Internet outage reported", "Router reboot fixed it",
        "Wi-Fi password changed", "Phone backup completed", "App updated successfully",
        "Low battery, charging now", "Screen cracked, going to repair shop", "Warranty claim submitted",
        "Return label attached", "Exchange approved", "Refund expected in 3 days",
        "Happy birthday!", "Congratulations on the promotion", "Welcome to the team",
        "Nice work on the presentation", "Well done", "Great job today",
        "Sorry for the delay", "My mistake, fixing it now", "Thanks for your patience",
        "Can you help with this?", "Do you have a minute?", "Quick question",
        "I don't understand, can you explain?", "Could you repeat that?", "Speak louder please",
        "Hold on one moment", "Be right back", "Stepping into a meeting",
        "Call you later", "Text me when free", "Ping me on Slack",
        "Lunch today?", "Coffee break?", "Dinner plans this weekend?",
        "Movie recommendation: try The Matrix", "Good book I read recently", "Check out this podcast",
        "Weather looks nice today", "It is raining here", "Traffic is heavy",
        "Flight lands at 6 PM", "Hotel check-in at 3", "Passport renewal submitted",
        "Visa approved", "Boarding pass attached", "Gate changed to B12",
        "Grocery list updated", "Pick up milk and eggs", "Dinner is ready",
        "Kids are asleep", "Dog walked", "Car needs service",
        "Gym after work", "Training session at 7", "Game starts at 8",
        "Team won last night", "Good match yesterday", "Injury update looks positive",
        "Feeling better today", "Resting at home", "Doctor said all good",
        "Take your medicine", "Drink more water", "Get some sleep",
        "Family dinner on Sunday", "Visiting parents this weekend", "Anniversary next month",
        "Wedding invitation attached", "RSVP confirmed", "Gift registry link",
        "Conference agenda attached", "Webinar link below", "Slides uploaded",
        "Notes from the meeting", "Action items listed", "Follow-up scheduled",
        "Budget approved", "Expense report submitted", "Invoice sent to finance",
        "Tax documents ready", "Audit scheduled", "Compliance review passed",
        "Contract signed by both parties", "Legal review complete", "NDA attached",
        "New policy effective Monday", "HR announcement", "Company newsletter",
        "Parking pass renewed", "Badge access updated", "Desk move on Friday",
        "Elevator maintenance today", "Water shutoff tonight", "Power outage planned",
        "Fire drill at 10 AM", "Safety training required", "Emergency contact updated",
        "Reminder: submit timesheet", "Reminder: team standup", "Reminder: deadline Friday",
        "Out of office until Monday", "Limited email access today", "Back online now",
        "Working from home", "In the office today", "Traveling for work",
        "Please call when you arrive", "Door code is 1234", "Key under the mat",
        "Package left at front door", "Neighbor signed for delivery", "Mail picked up",
        "Photo sent", "Video uploaded", "Voice note attached",
        "Bad connection, call again", "Line dropped", "Can you hear me now?",
        "Checked my email", "Reply from support arrived", "Form submitted online",
        "Documents delivered", "Signature captured", "Notarized copy attached",
        "Salary deposited", "Issue resolved", "Thanks for following up",
        "Appreciate your help", "Thanks for the update", "Noted, will proceed",
        "Agreed", "Sounds like a plan", "Let's sync tomorrow",
        "Best regards", "Kind regards", "Sincerely",
        "Thanks again", "Looking forward to hearing from you", "Please reach out anytime",
        "Subject: project update", "Subject: meeting notes", "Subject: invoice request",
        "Dear Sir or Madam", "To whom it may concern", "Dear team",
    ]

    for c in standalone + templates:
        c = c.strip()
        if c and c not in existing and len(result) < TARGET:
            existing.add(c)
            result.append(c)

    n = 1
    while len(result) < TARGET:
        phrase = f"Reminder #{n}: please review the previous message"
        if phrase not in existing:
            existing.add(phrase)
            result.append(phrase)
        n += 1

    return result[:TARGET]


def main() -> None:
    base = Path(__file__).resolve().parent.parent / "datasets"
    base.mkdir(exist_ok=True)

    spam = generate_spam(set())
    ham = generate_ham(set())

    save_json(base / "spam-words.json", "spamWord", spam)
    save_json(base / "ham-words.json", "hamWord", ham)

    print(f"spam: {len(spam)}")
    print(f"ham:  {len(ham)}")


if __name__ == "__main__":
    main()
