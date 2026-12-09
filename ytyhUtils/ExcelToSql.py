import openpyxl
def sql_str(s):
    if s is None:
        return "NULL"
    s = str(s).strip()
    if not s:
        return "''"
    return "'" + s.replace("'", "''") + "'"
def sql_num(v):
    if v is None or v == "":
        return "NULL"
    if isinstance(v, float) and v == int(v):
        return str(int(v))
    return str(v)
def has_value(v):
    return v is not None and str(v).strip() != ""

def build_scm_list_insert(ws):
    lines = [
        "INSERT INTO `black_white_list`.`scm_list`",
        "(`company_name`,`uscc`,`coeff_rating`,`match_rating`)",
        "VALUES",
    ]
    vals = []
    for row in ws.iter_rows(values_only=True):
        if not row or row[0] is None:
            continue
        if isinstance(row[0], str) and ("备注" in row[0] or row[0] == "序号"):
            continue
        if not isinstance(row[0], int):
            continue
        _, company, uscc, coeff, match = row[:5]
        if not has_value(company) or not has_value(uscc) or not has_value(coeff) or not has_value(match):
            continue
        part = "(" + ",".join(
            [
                sql_str(company),
                sql_str(uscc),
                sql_num(coeff),
                sql_num(match),
            ]
        ) + ")"
        vals.append(part)
    if not vals:
        return [], 0
    lines.append(",\n".join(vals) + ";")
    return lines, len(vals)

def build_scm_relation_insert(ws):
    custom_type_map = {"企业": 1, "个人": 2}
    relation_map = {"上游": 1, "下游": 2}
    lines = [
        "INSERT INTO `black_white_list`.`scm_relation`",
        "(`company_name`,`uscc`,`custom_type`,`custom_name`,`custom_uscc`,`sys_custom_name`,",
        " `relation_type`,`agreement_amount`,`scm_deal_amount`,",
        " `distributor_deal_amount`,`acct_payable_balance`,`description`)",
        "VALUES",
    ]
    vals = []
    for row in ws.iter_rows(values_only=True):
        if not row or row[0] is None:
            continue
        if isinstance(row[0], str) and ("备注" in row[0] or row[0] == "序号"):
            continue
        if not isinstance(row[0], int):
            continue
        _, company, uscc, ct, cname, cuscc, sysname, rel, agr, scm, dist, pay, desc = row[:13]
        if not has_value(company) or not has_value(uscc) or not has_value(cname) or not has_value(cuscc) or not has_value(sysname):
            continue
        ct_code = custom_type_map.get(ct, 1)
        rel_code = relation_map.get(rel, 1)
        desc = desc or ""
        part = "(" + ",".join(
            [
                sql_str(company),
                sql_str(uscc),
                str(ct_code),
                sql_str(cname),
                sql_str(cuscc),
                sql_str(sysname),
                str(rel_code),
                sql_num(agr),
                sql_num(scm),
                sql_num(dist),
                sql_num(pay),
                sql_str(desc),
            ]
        ) + ")"
        vals.append(part)
    if not vals:
        return [], 0
    lines.append(",\n".join(vals) + ";")
    return lines, len(vals)

def main():
    # windows使用
    # xlsx = r"c:/Users/moon/MyDocument/白名单/44白名单-皇朝马汉-海科20261208.xlsx"
    # out = r"c:/Users/moon/MyDocument/白名单/sql20261209.sql"
    xlsx = "/Users/moon/MyDocument/白名单/44白名单-皇朝马汉-海科20261208.xlsx"
    out = "/Users/moon/MyDocument/白名单/sql20261209.sql"
    wb = openpyxl.load_workbook(xlsx, read_only=True, data_only=True)
    list_lines, list_count = build_scm_list_insert(wb.worksheets[0])
    relation_lines, relation_count = build_scm_relation_insert(wb.worksheets[1])
    lines = []
    if list_lines:
        lines.extend(list_lines)
    if list_lines and relation_lines:
        lines.append("")
    if relation_lines:
        lines.extend(relation_lines)
    with open(out, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
    print("Wrote", list_count, "scm_list rows and", relation_count, "scm_relation rows to", out)
#行内白名单添加excle-->sql执行python
if __name__ == "__main__":
    main()