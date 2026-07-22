# What this code reveals
* SRP (Single Responsibility Principle)
    * AlertService only provides alerts.
    * Account deals with bank accounts only.
* Factory Pattern
    * AccountFactory.create() generates either SavingsAccount or CurrentAccount.
* Observer Pattern
    * SMSAlert observes account changes.
    * Every deposit or withdrawal automatically generates an SMS alert.