# Accounts

Answers: Do I need to require an account?; when should I offer guest access or guest checkout?; how should sign-up and sign-in work?; when should I offer passkeys and what is the fallback?; how can someone recover or delete their account?

## Requiring an account

### Guest access or an account

| Access | Choose it when |
|---|---|
| Guest access, meaning use without signing in | The user can finish the task without coming back to their own saved data. (DS15, DS17) |
| Guest access with a reference | The user needs to check the outcome of a one-off transaction. Send a unique reference by email or text; they look up the status with it plus their name or email. (DS15) |
| Account | The task depends on returning to the user's own data, such as regularly updating a saved record. (DS15, DS17) |

Rules:

- Let the user see what the product does before asking for an account, and require it only at the step that needs it, such as purchase in a shopping app. At that step, say what the account gives them. (DS15, DS17)

Check: walk the task signed out and find the first step that needs the account; nothing before it asks for one.

### Guest checkout

Use when: retail checkout. Let the user buy as a guest. (EC-01)

Rules:

- Make the guest option the most prominent choice at the account step: a button, not a text link, labelled with the word "guest" (such as "Check out as guest"), placed above sign-in. (EC-07)
- Show that choice before asking for an email address. If the user enters an email linked to an account, they can still continue as a guest. (EC-07, synthesis)
- Offer optional account creation on the order confirmation page, not during checkout. (EC-01)

Check: start from the cart signed out at a narrow width. Complete guest checkout with an email address linked to an existing account.

Step order: [Checkout](commerce.md#checkout).

## Sign-up, sign-in and passkeys

### Sign-up

Rules:

- Make creating an account and signing in clearly different paths, not two options side by side that users can miss or confuse. Give account creation its own screen with nothing else on it. (DS15)
- Label new credentials as new, such as "Create a password", so users do not enter an existing one. (DS15)
- Avoid CAPTCHAs and other cognitive tests at sign-up. (DS15)
- Ask for each detail once in the sign-up flow. (DS15)

Check: arrive as a new user and as a returning user from the same entry page. Each takes the intended path and sign-up asks for each detail once.

### Sign-in options

Rules:

- Lead with the sign-in method most useful to your users and give the others less weight. (DS16)
- Name a device method on its button, such as "Sign in with Face ID", and show it only on devices that support it. (DS17)
- Apple apps that require accounts: consider Sign in with Apple. Without it, Apple prefers passkeys on iOS, iPadOS, macOS and visionOS. (DS17)
- Allow paste and password-manager autofill for credentials and one-time codes, at sign-in and in recovery. (A11)

Check: try the primary and alternate methods on a supported device, then check the choices on a device without the primary method.

WCAG 2.2 requirement and exceptions: [3.3.8 Accessible Authentication (Minimum), AA](../accessibility/wcag.md#338-accessible-authentication-minimum-aa).

### Passkey setup and fallback

Use when: the user can sign in with a passkey, a credential stored by a device or credential manager and unlocked with a PIN, fingerprint or face. (DS16, DS17)

Rules:

- Offer to create a passkey after sign-in, in security settings, after account recovery and after the user re-authenticates for a sensitive action. (DS16)
- A dismissed or failed passkey setup lets the user continue, and security settings let them create one later. (DS16)
- An account created with a passkey also gets a recovery method at sign-up, such as email, phone or a social sign-in. (DS16)
- Offer existing passkeys early on the sign-in form, such as through browser autofill. (DS16)
- When a user who has a passkey signs in with a fallback because the passkey is not on this device, offer to create one here. (DS16)
- In security settings, label each passkey by its source, such as the credential manager that holds it, and number several from the same source so the user can tell which to delete. (DS16)

Check: decline setup, then create a passkey later. On a device without that passkey, sign in with the fallback and check that setup is offered again.

## Recovery and deletion

### Account recovery

Use when: the user has lost the sign-in methods they normally use and needs to regain the existing account. (DS35)

Rules:

- Label the recovery entry so users of every sign-in method recognise it, including users who lost a passkey. (synthesis)
- Recover through a method independent of the lost one. Send recovery codes only to an email address or phone number verified before the loss. (DS16, DS35)
- NIST SP 800-63B-4 (US federal services) sets recovery by the account's maximum authentication assurance level (AAL), how sure the service must be that the user controls their credentials: (DS35)
  - Accounts without identity proofing (at most AAL1): a saved recovery code, a code sent to a verified recovery address, or a code through a recovery contact the user set up.
  - AAL2: two recovery codes obtained by different methods, or one recovery code plus a single-factor authenticator still bound to the account, or repeated identity proofing if the account was proofed.
  - Every recovery sends a notification to the user or their designee, with contact details for reporting a recovery they did not make.
- After recovery, let the user set up a replacement sign-in method, and offer a passkey. (DS16, DS35)

Check: start signed out without the usual sign-in method. Try one usable and one unavailable recovery method, then sign in again with the replacement.

### Account deletion

Use when: the user wants to close the account and remove its data. (DS17)

Rules:

- Put deletion in account settings and keep it findable, never only inside the privacy policy or terms. Apple requires apps that create accounts to let users start deletion in the app, or link straight to the web page that does it. (DS17, DS83)
- Let users delete without giving a reason, answering a retention offer, or supplying new personal data such as a phone number. Ask them to sign in again only where security requires it. (DS83, H04, synthesis)
- Offer real deletion, not only deactivation. Say which records the service must keep and why. (DS17)
- Keep the deletion flow equally short on every platform that offers it. (DS17)
- If deletion can be scheduled, offer immediate deletion too. Say when deletion will complete and notify the user once it has. (DS17)
- Before deletion, say whether any subscription billing continues, as App Store subscriptions do until cancelled, and where to cancel it. Allow deletion even when the subscription was bought elsewhere. (DS17)

Check: find deletion from account settings and complete it on each supported platform. Verify the stated effects on the account, retained records and any active subscription.

Related: [Destructive actions and confirmation](forms-and-errors.md#destructive-actions-and-confirmation), [Subscription cancellation](commerce.md#subscription-cancellation), [Notifications](states-and-feedback.md#notifications).
