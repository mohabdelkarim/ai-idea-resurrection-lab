# Generic HTTP CSV / TSV datasource plugin

**Repository:** [grafana/grafana](https://github.com/grafana/grafana)
**Issue:** [grafana/grafana#3305](https://github.com/grafana/grafana/issues/3305)
**Reactions:** 44 👍
**Created:** 2015-11-21T15:57:41Z
**Last Activity:** 2024-02-20T01:46:21Z
**Labels:** type/feature-request, area/datasource, stale

---

## Original Description

Timesires data is often stored in TSV or CSV files that slowly get appended to in cases where databases are not setup.

It would be great to be able to pull data such as this into grafana.

I started working on a datasource plugin for such a case https://github.com/addshore/grafana-tsv-datasource

This currently allows you to specify a TSV file over HTTP and load it into grafana.
It supports different column layouts so long as there is a date that can be parsed by JavaScript and a value in the mix.
It also supports files with and without data headings.

I open this for general tracking and to let people know there is some code that can kind of do this now!


---

*Resurrected by Resurrection Bot 🧬*
