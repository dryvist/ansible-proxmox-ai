# App-agent matrix

Generated from `llm_router_app_agent_tiers`; a test fails when this file drifts.

## vikunja-read

- App: vikunja
- Tier: read
- MCP server: vikunja_read
- OpenBao token field: VIKUNJA_AGENT_READ_TOKEN
- Allowed tools:
  - vikunja_tasks
  - vikunja_projects
  - vikunja_labels
  - vikunja_filters

## vikunja-write

- App: vikunja
- Tier: write
- MCP server: vikunja_write
- OpenBao token field: VIKUNJA_AGENT_WRITE_TOKEN
- Allowed tools:
  - vikunja_tasks
  - vikunja_projects
  - vikunja_labels
  - vikunja_filters

## vikunja-clerk

- App: vikunja
- Tier: write
- MCP server: vikunja_clerk
- OpenBao token field: VIKUNJA_AGENT_CLERK_TOKEN
- Allowed tools:
  - vikunja_tasks
  - vikunja_projects
  - vikunja_labels

## zammad-write

- App: zammad
- Tier: write
- MCP server: zammad_write
- OpenBao token field: ZAMMAD_AGENT_WRITE_TOKEN
- Transport: HTTP
- Allowed tools:
  - get_current_user
  - search_tickets
  - get_ticket
  - get_ticket_articles
  - create_ticket
  - update_ticket
  - add_internal_note
  - list_tags
  - set_ticket_tags
  - link_tickets

## zammad-clerk

- App: zammad
- Tier: write
- MCP server: zammad_clerk
- OpenBao token field: ZAMMAD_CLERK_TOKEN
- Transport: HTTP
- Allowed tools:
  - get_current_user
  - search_tickets
  - get_ticket
  - get_ticket_articles
  - create_ticket
  - update_ticket
  - add_internal_note
  - list_tags
  - set_ticket_tags
  - link_tickets

## youtrack-write

- App: youtrack
- Tier: write
- MCP server: youtrack_write
- OpenBao token field: YOUTRACK_AGENT_WRITE_TOKEN
- Transport: HTTP
- Allowed tools:
  - search_issues
  - get_issue
  - create_issue
  - update_issue
  - get_issue_comments
  - add_issue_comment
  - get_issue_fields_schema
  - find_projects
  - get_project
  - find_user
  - link_issues
  - manage_issue_tags
  - log_work
  - get_saved_issue_searches
  - get_current_user
  - search_articles
  - get_article

## youtrack-clerk-write

- App: youtrack
- Tier: write
- MCP server: youtrack_clerk_write
- OpenBao token field: YOUTRACK_YOUTRACK_CLERK_RW_API_TOKEN
- Transport: HTTP
- Allowed tools:
  - search_issues
  - get_issue
  - create_issue
  - update_issue
  - get_issue_comments
  - add_issue_comment
  - get_issue_fields_schema
  - find_projects
  - get_project
  - find_user
  - link_issues
  - manage_issue_tags
  - log_work
  - get_saved_issue_searches
  - get_current_user
  - search_articles
  - get_article

## youtrack-eval-write

- App: youtrack
- Tier: write
- MCP server: youtrack_eval_write
- OpenBao token field: YOUTRACK_YOUTRACK_EVAL_RW_API_TOKEN
- Transport: HTTP
- Allowed tools:
  - search_issues
  - get_issue
  - create_issue
  - update_issue
  - get_issue_comments
  - add_issue_comment
  - get_issue_fields_schema
  - find_projects
  - get_project
  - find_user
  - link_issues
  - manage_issue_tags
  - log_work
  - get_saved_issue_searches
  - get_current_user
  - search_articles
  - get_article

## semaphore-write

- App: semaphore
- Tier: write
- MCP server: semaphore_write
- OpenBao token field: SEMAPHORE_AGENT_WRITE_TOKEN
- Allowed tools:
  - list_projects
  - list_templates
  - get_template
  - list_tasks
  - filter_tasks
  - get_task
  - get_task_raw_output
  - get_waiting_tasks
  - get_latest_failed_task
  - analyze_task_failure
  - run_task
  - stop_task

## semaphore-read

- App: semaphore
- Tier: read
- MCP server: semaphore_read
- OpenBao token field: SEMAPHORE_AGENT_READ_TOKEN
- Allowed tools:
  - list_projects
  - list_templates
  - get_template
  - list_tasks
  - filter_tasks
  - get_task
  - get_task_raw_output
  - get_waiting_tasks
  - get_latest_failed_task
  - analyze_task_failure
