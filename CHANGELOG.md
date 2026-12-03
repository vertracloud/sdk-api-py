# Changelog

## [0.5.1](https://github.com/vertracloud/sdk-api-py/compare/v0.5.0...v0.5.1) (2026-12-03)


### Features

* **moves:** read region moves of apps and databases ([227b6a5](https://github.com/vertracloud/sdk-api-py/commit/227b6a5adb91e34f063dd3a710cc5b2d9f39a3cf))

## [0.5.0](https://github.com/vertracloud/sdk-api-py/compare/v0.4.4...v0.5.0) (2026-11-27)


### ⚠ BREAKING CHANGES

* the create bodies of apps, apps from image and databases no longer take node, and the NODE_NOT_ALLOWED / NODE_NOT_IN_REGION codes were removed. node in responses is the server name (str).
* cluster was removed from APIApplication and APIDatabase.

### Features

* node removed from creation params ([e8acf00](https://github.com/vertracloud/sdk-api-py/commit/e8acf0056359f50167533d08c28c1c1d8eaf832c))
* region and node replace cluster ([7bdc46c](https://github.com/vertracloud/sdk-api-py/commit/7bdc46c1aee07ce501eadf62004ee5baf29a39d8))

## [0.4.4](https://github.com/vertracloud/sdk-api-py/compare/v0.4.3...v0.4.4) (2026-11-24)


### Features

* auto restart, one-time database passwords, live metrics and metric events ([fca97c0](https://github.com/vertracloud/sdk-api-py/commit/fca97c0894f228c1f9a7dc17afbb5ab549f3284f))

## [0.4.3](https://github.com/vertracloud/sdk-api-py/compare/v0.4.2...v0.4.3) (2026-11-20)


### Features

* **apps:** download an app as a snapshot and stream it to disk ([fe517aa](https://github.com/vertracloud/sdk-api-py/commit/fe517aa66340fdd8012a029863f2300589018c1a))
* **databases:** reset and delete run right away ([25a1635](https://github.com/vertracloud/sdk-api-py/commit/25a163521993b41f8c90f1f5165a1caa11477afe))
* **snapshots:** follow snapshot jobs and stream downloads to a file ([3818624](https://github.com/vertracloud/sdk-api-py/commit/381862465befbe645ada8f818fb670441e42d54f))
* **transport:** read response bodies in chunks ([22d4251](https://github.com/vertracloud/sdk-api-py/commit/22d4251f3761830b14826e7d4d0ceda72f6578eb))

## [0.4.2](https://github.com/vertracloud/sdk-api-py/compare/v0.4.1...v0.4.2) (2026-11-11)


### Features

* **images:** rebuild an image from its current source ([8d60642](https://github.com/vertracloud/sdk-api-py/commit/8d6064266563d78d7ce3e66c8ab2c8e4dc20ea8e))

## [0.4.1](https://github.com/vertracloud/sdk-api-py/compare/v0.4.0...v0.4.1) (2026-11-03)


### Features

* add web analytics methods ([4985613](https://github.com/vertracloud/sdk-api-py/commit/4985613abd00f0e98041f5ea04344d862efc5367))

## [0.4.0](https://github.com/vertracloud/sdk-api-py/compare/v0.3.3...v0.4.0) (2026-11-01)


### ⚠ BREAKING CHANGES

* drop PlanGrid and the grid field of the plans catalog
* replace UserPlanName with PlanName

### Features

* drop PlanGrid and the grid field of the plans catalog ([eab8c5e](https://github.com/vertracloud/sdk-api-py/commit/eab8c5e778b553d8ffa8f49255c349878940b054))
* replace UserPlanName with PlanName ([49ff393](https://github.com/vertracloud/sdk-api-py/commit/49ff39316ee9812102ef47efe934548fca2fb19e))
* support the new plans, plans listing and order quote ([f8bb0a2](https://github.com/vertracloud/sdk-api-py/commit/f8bb0a20f8d3f25ce6b2520caf947ab65848f88d))

## [0.3.3](https://github.com/vertracloud/sdk-api-py/compare/v0.3.2...v0.3.3) (2026-10-30)


### Features

* add locked_deploy_settings to applications ([6294bc1](https://github.com/vertracloud/sdk-api-py/commit/6294bc11ae5e1471ef68c997dbf875c8efdd4a69))
* add templates and stacks resources ([f638dde](https://github.com/vertracloud/sdk-api-py/commit/f638dde5c4df10070f5a0485fa5e3f1fafae02d1))

## [0.3.2](https://github.com/vertracloud/sdk-api-py/compare/v0.3.1...v0.3.2) (2026-10-25)


### Features

* add images resource and database engine versions ([2136b86](https://github.com/vertracloud/sdk-api-py/commit/2136b86739608096c9e4590589b3aca2f42d1777))

## [0.3.1](https://github.com/vertracloud/sdk-api-py/compare/v0.3.0...v0.3.1) (2026-10-22)


### Features

* **apps:** Deno, .NET and Elixir and language on create ([c7a7bb3](https://github.com/vertracloud/sdk-api-py/commit/c7a7bb3e4141d8f0c45853807acfd49719841100))
* **apps:** remove cleanup_old_runtime_language from the restart body ([e8aa75d](https://github.com/vertracloud/sdk-api-py/commit/e8aa75daf69752af8ea16048e84e85857f613ff4))

## [0.3.0](https://github.com/vertracloud/sdk-api-py/compare/v0.2.2...v0.3.0) (2026-10-22)


### ⚠ BREAKING CHANGES

* plan names and multiple custom domains per app

### Features

* plan names and multiple custom domains per app ([1df9eab](https://github.com/vertracloud/sdk-api-py/commit/1df9eab6d548a6136409652419afd26dbd6c8b41))


### Bug Fixes

* drop the Authorization header when a redirect changes scheme, host or port ([70f5451](https://github.com/vertracloud/sdk-api-py/commit/70f5451d8ee02579344ac2fde46a16ed1b9952eb))
* reject empty and dot path segments before sending a request ([2964db9](https://github.com/vertracloud/sdk-api-py/commit/2964db9c6da64ce0427ee4b4c2975b012edbad8e))
* **upload:** escape quotes and reject CR/LF in multipart Content-Disposition ([e56ebb0](https://github.com/vertracloud/sdk-api-py/commit/e56ebb0ef9717cd45d766d94905225ede8c4466e))

## [0.2.2](https://github.com/vertracloud/sdk-api-py/compare/v0.2.1...v0.2.2) (2026-10-18)


### Bug Fixes

* support async app creation (building status, wait_until_ready) ([044a73f](https://github.com/vertracloud/sdk-api-py/commit/044a73f981f540e1e070d52c0243469448243e46))

## [0.2.1](https://github.com/vertracloud/sdk-api-py/compare/v0.2.0...v0.2.1) (2026-10-15)


### Features

* **blob:** add rename_on_conflict to put and copy ([6773c4c](https://github.com/vertracloud/sdk-api-py/commit/6773c4cfa63032875dfe1b3f92967fe3128b4e7c))

## [0.2.0](https://github.com/vertracloud/sdk-api-py/compare/v0.1.5...v0.2.0) (2026-10-15)


### Features

* add Blob Storage resource ([77cb94d](https://github.com/vertracloud/sdk-api-py/commit/77cb94d692612fb8a663330208738c89f402a4c7))
* add expires_at to Pix payment and order status ([fa087b8](https://github.com/vertracloud/sdk-api-py/commit/fa087b887b17c4f188713e3c8002ad5065fc81fa))
* web_content on blob custom domains ([6cc7d84](https://github.com/vertracloud/sdk-api-py/commit/6cc7d84538ab666737bafe9b697f5db0410a95c7))

## [0.1.5](https://github.com/vertracloud/sdk-api-py/compare/v0.1.4...v0.1.5) (2026-10-12)


### Features

* **apps:** releases, rollback, deploy settings and upload message ([496c984](https://github.com/vertracloud/sdk-api-py/commit/496c984fa45352c58bd6dbff52a41cbd87a334b4))
* **types:** add first_started_at to APIApplicationRelease ([71fbdb9](https://github.com/vertracloud/sdk-api-py/commit/71fbdb9a5d90bfc31a86239419013b9301f819a5))

## [0.1.4](https://github.com/vertracloud/sdk-api-py/compare/v0.1.3...v0.1.4) (2026-10-10)


* release 0.1.4 ([b8a1182](https://github.com/vertracloud/sdk-api-py/commit/b8a1182904949ea6676b6dca7da4e25a5aaa4a35))


### Features

* **apps:** add destination path option to file upload ([e19372d](https://github.com/vertracloud/sdk-api-py/commit/e19372d3302481fa5e509d3e9f0f0c040c6731d3))

## [0.1.3](https://github.com/vertracloud/sdk-api-py/compare/v0.1.2...v0.1.3) (2026-10-05)


* release 0.1.3 ([65123be](https://github.com/vertracloud/sdk-api-py/commit/65123bec19e4cf26303e71706bfbc6bc678669ce))


### Features

* **billing:** billing details, card provider and new order fields ([f3191a5](https://github.com/vertracloud/sdk-api-py/commit/f3191a5b6666a007f92b0b42b55e13926a502ab7))

## [0.1.2](https://github.com/vertracloud/sdk-api-py/compare/v0.1.1...v0.1.2) (2026-09-30)


### ⚠ BREAKING CHANGES

* remove autorestart/auto_restart field from the application contract

* release 0.1.2 ([8e9ff23](https://github.com/vertracloud/sdk-api-py/commit/8e9ff23fe22ea9fe6416d2f4259751ed8cf2584f))


### Features

* remove autorestart/auto_restart field from the application contract ([07ec328](https://github.com/vertracloud/sdk-api-py/commit/07ec32865b341e7fafd02926fb7192b91a858dd4))

## [0.1.1](https://github.com/vertracloud/sdk-api-py/compare/v0.1.0...v0.1.1) (2026-09-23)


### Bug Fixes

* drop resource-organization segment from folder and favorite routes ([2836fec](https://github.com/vertracloud/sdk-api-py/commit/2836fec743039789f2bdbc62f80db4b9cae23563))

## 0.1.0 (2026-09-23)


### Features

* add apps, databases, snapshots, account, workspaces and billing resources ([9c67589](https://github.com/vertracloud/sdk-api-py/commit/9c6758937e20b4fadb4f413cadba2884868b6e14))
* add HTTP transport and error types ([0ff9ac5](https://github.com/vertracloud/sdk-api-py/commit/0ff9ac5ef13235ab10d83d5e869235ec1f73bd36))
* add SSE realtime log streaming ([753cd7f](https://github.com/vertracloud/sdk-api-py/commit/753cd7f0433539eb5f291a7f5b582ac1dc0c043a))

## Changelog
