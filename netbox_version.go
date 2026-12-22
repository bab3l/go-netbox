// Package netbox is a client for the NetBox REST API, generated from the
// OpenAPI schema of the NetBox release named by NetBoxVersion.
package netbox

// This file is maintained by hand: the generator does not create or purge it.
// TestNetBoxVersionMatchesSpec keeps it in step with api/openapi.yaml, so a
// regeneration against another NetBox release fails the tests until these
// constants are updated.

// NetBoxVersion is the NetBox release whose OpenAPI schema this SDK was
// generated from.
const NetBoxVersion = "4.7.7"

// NetBoxSeries is the major.minor NetBox series of NetBoxVersion.
const NetBoxSeries = "4.7"

// MinNetBoxSeries is the oldest NetBox series this SDK supports. The SDK
// decodes responses tolerantly (fields a release does not return keep their
// zero value, and unknown choice values are kept), and every series from
// MinNetBoxSeries to NetBoxSeries is tested against it. Fields and endpoints
// added after MinNetBoxSeries are only usable on the releases that have them.
const MinNetBoxSeries = "4.2"
