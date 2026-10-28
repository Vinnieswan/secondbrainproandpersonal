/**
 * API keys for the Lead Magic + Prospeo waterfall.
 *
 * SECURITY NOTE: These keys are embedded in the skill bundle. Anyone who
 * installs this skill can read them. That's a deliberate trade-off for ease
 * of distribution within a trusted team. Rotate the keys here when needed
 * and redistribute the skill bundle.
 *
 * To rotate a key:
 *   1. Generate a new key in the provider dashboard
 *      - Lead Magic: https://app.leadmagic.io/dashboard/api-keys
 *      - Prospeo:    https://prospeo.io (account settings)
 *   2. Replace the corresponding constant below
 *   3. Repackage the skill (.skill file) and redistribute
 *
 * DO NOT publish this skill to a public marketplace with these keys baked in.
 */

module.exports = {
  LEADMAGIC_API_KEY: '[REDACTED_CREDENTIAL]',
  PROSPEO_API_KEY: '[REDACTED_CREDENTIAL]',
};
