import inro.modeller as _m
import json as _json


class ModifyMatrixDescription(_m.Tool()):
    matrix_ids = _m.Attribute(str)
    description_tmpt = _m.Attribute(str)

    def page(self):
        pb = _m.ToolPageBuilder(self)
        pb.title = "Modify matrix description"
        pb.description = "Set the matrix based on a name template"
        pb.add_select_matrix(
            "matrix_ids", title="Matrices to modify:", id=True, multiple=True)
        pb.add_text_box("description_tmpt", title="Matrix description template")
        return pb.render()


    def run(self):
        self.tool_run_msg = ""
        try:
            matrix_ids = _json.loads(self.matrix_ids)
            self(matrix_ids, self.description_tmpt)
            self.tool_run_msg = f"{len(matrix_ids)} modified"
        except Exception as error:
            self.tool_run_msg = _m.PageBuilder.format_exception(exception=error, chain=False)
            raise

    @_m.logbook_trace("Modify matrix descriptions")
    def __call__(self, matrix_ids, description_tmpt, emmebank=None):
        _m.logbook_snapshot({"matrix_id": matrix_ids, "description_tmpt": description_tmpt})
        if emmebank is None:
            emmebank = _m.Modeller().emmebank
        for matrix_id in matrix_ids:
            matrix = emmebank.matrix(matrix_id)
            tmplt_keys = {
                "description": matrix.description,
                "name": matrix.name,
                "id": matrix.id,
            }
            matrix.description = description_tmpt.format(**tmplt_keys)

    def to_snapshot(self):
        snapshot = {
            "matrix_ids": _json.loads(self.matrix_ids), 
            "description_tmpt": self.description_tmpt
        }
        return _json.dumps(snapshot)

    def from_snapshot(self, snapshot):
        snapshot = _json.loads(snapshot)
        self.matrix_ids = _json.dumps(snapshot["matrix_ids"])
        self.description_tmpt = snapshot["description_tmpt"]
