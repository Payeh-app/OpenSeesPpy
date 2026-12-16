# @see file:///C:/Users/Administrator/Documents/Payeh-Next/knowledge/code-map/aes/OpenSeesPpy/commands/recorder_commands.py.md
"""Typed OpenSees recorder commands — TCL compilation only here.

See OpenSeesPpySrc/docs/command_layers.md.
"""

from __future__ import annotations

from typing import Any, Sequence


class _RecorderCommands:
  def __init__(self, owner: Any) -> None:
      self._owner = owner

  def _apply_stream_options(
      self,
      args: list[Any],
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
    ) -> None:
      if file is not None:
        args.extend(["-file", file])
      if file_add is not None:
        args.extend(["-fileAdd", file_add])
      if csv is not None:
        args.extend(["-csv", csv])
      if xml is not None:
        args.extend(["-xml", xml])
      if binary is not None:
        args.extend(["-binary", binary])
      if tcp is not None:
        host, port = tcp
        args.extend(["-tcp", host, port])
      if close_on_write:
        args.append("-closeOnWrite")
      if precision is not None:
        args.extend(["-precision", precision])
      if scientific:
        args.append("-scientific")

  @staticmethod
  def _apply_common_css_options(
      args: list[Any],
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      control_recorder: int | None = None,
      dofs_first: bool = False,
    ) -> None:
      if control_recorder is not None:
        args.extend(["-controlRecorder", control_recorder])
      if dofs_first:
        # Entity-major: dofs contiguous per ele/node/nodePair
        args.append("-dofsFirst")
      if process is not None:
        if isinstance(process, (list, tuple)):
          if isinstance(proc_grp_num, (list, tuple)):
            for idx, stage in enumerate(process):
              args.extend(["-process", stage])
              if idx < len(proc_grp_num) and proc_grp_num[idx] is not None and int(proc_grp_num[idx]) != -1:
                args.extend(["-procGrpNum", int(proc_grp_num[idx])])
            proc_grp_num = None
          elif len(process) > 1 and proc_grp_num is not None and int(proc_grp_num) != -1:
            # Staged reduce: -process sum -procGrpNum nEle -process SRSS
            args.extend(["-process", process[0], "-procGrpNum", int(proc_grp_num)])
            for stage in process[1:]:
              args.extend(["-process", stage])
            proc_grp_num = None
          else:
            args.extend(["-process", *process])
        else:
          args.extend(["-process", process])
      if proc_grp_num is not None:
        if isinstance(proc_grp_num, (list, tuple)):
          if proc_grp_num and proc_grp_num[0] is not None and int(proc_grp_num[0]) != -1:
            args.extend(["-procGrpNum", int(proc_grp_num[0])])
        elif int(proc_grp_num) != -1:
          args.extend(["-procGrpNum", int(proc_grp_num)])

  def _apply_node_selection(
      self,
      args: list[Any],
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
    ) -> None:
      if nodes:
        args.extend(["-node", *nodes])
      if node_range is not None:
        start, end = node_range
        args.extend(["-nodeRange", start, end])
      if region is not None:
        args.extend(["-region", region])

  def _apply_element_selection(
      self,
      args: list[Any],
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
    ) -> None:
      if elements is not None:
        args.extend(["-ele", *elements])
      if ele_range is not None:
        start, end = ele_range
        args.extend(["-eleRange", start, end])
      if region is not None:
        args.extend(["-region", region])

  def _node_family(
      self,
      type_name: str,
      response: str,
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      dT: float | None = None,
      rTolDt: float | None = None,
      time_series: Sequence[int] | str | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      control_recorder: int | None = None,
      dofs_first: bool = False,
    ) -> Any:
      args: list[Any] = []
      if time:
        args.append("-time")
      if dT is not None:
        args.extend(["-dT", dT])
      if rTolDt is not None:
        args.extend(["-rTolDt", rTolDt])
      if time_series == "auto":
        args.extend(["-seriesTag", "auto"])
      elif time_series is not None:
        args.extend(["-timeSeries", *time_series])
      self._apply_stream_options(args, file, xml, binary, csv, file_add, tcp, close_on_write, precision, scientific)
      self._apply_node_selection(args, nodes, node_range, region)
      if dofs:
        args.extend(["-dof", *dofs])
      self._apply_common_css_options(args, process, proc_grp_num, control_recorder, dofs_first)
      args.append(response)
      return self._owner._recorder_raw(type_name, *args)

  def Node(
      self,
      response: str,
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      dT: float | None = None,
      rTolDt: float | None = None,
      time_series: Sequence[int] | str | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._node_family(
        "Node",
        response,
        nodes,
        node_range,
        region,
        dofs,
        time,
        dT,
        rTolDt,
        time_series,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def EnvelopeNode(
      self,
      response: str,
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      rTolDt: float | None = None,
      time_series: Sequence[int] | str | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._node_family(
        "EnvelopeNode",
        response,
        nodes,
        node_range,
        region,
        dofs,
        time,
        None,
        rTolDt,
        time_series,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def ResidNode(
      self,
      response: str,
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      rTolDt: float | None = None,
      time_series: Sequence[int] | str | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._node_family(
        "ResidNode",
        response,
        nodes,
        node_range,
        region,
        dofs,
        time,
        None,
        rTolDt,
        time_series,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def ConditionalNode(
      self,
      response: str,
      control_recorder: int,
      nodes: Sequence[int] | None = None,
      node_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      rTolDt: float | None = None,
      time_series: Sequence[int] | str | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._node_family(
        "ConditionalNode",
        response,
        nodes,
        node_range,
        region,
        dofs,
        time,
        None,
        rTolDt,
        time_series,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        control_recorder,
        dofs_first,
      )

  def _element_family(
      self,
      type_name: str,
      response_args: Sequence[Any],
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      dT: float | None = None,
      rTolDt: float | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      control_recorder: int | None = None,
      dofs_first: bool = False,
    ) -> Any:
      args: list[Any] = []
      if time:
        args.append("-time")
      if dT is not None:
        args.extend(["-dT", dT])
      if rTolDt is not None:
        args.extend(["-rTolDt", rTolDt])
      self._apply_stream_options(args, file, xml, binary, csv, file_add, tcp, close_on_write, precision, scientific)
      self._apply_element_selection(args, elements, ele_range, region)
      if dofs:
        args.extend(["-dof", *dofs])
      self._apply_common_css_options(args, process, proc_grp_num, control_recorder, dofs_first)
      args.extend(response_args)
      return self._owner._recorder_raw(type_name, *args)

  def Element(
      self,
      response_args: Sequence[Any],
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      dT: float | None = None,
      rTolDt: float | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._element_family(
        "Element",
        response_args,
        elements,
        ele_range,
        region,
        dofs,
        time,
        dT,
        rTolDt,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def EnvelopeElement(
      self,
      response_args: Sequence[Any],
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._element_family(
        "EnvelopeElement",
        response_args,
        elements,
        ele_range,
        region,
        dofs,
        time,
        None,
        None,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def ResidElement(
      self,
      response_args: Sequence[Any],
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._element_family(
        "ResidElement",
        response_args,
        elements,
        ele_range,
        region,
        dofs,
        time,
        None,
        None,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dofs_first,
      )

  def ConditionalElement(
      self,
      response_args: Sequence[Any],
      control_recorder: int,
      elements: Sequence[int] | None = None,
      ele_range: tuple[int, int] | None = None,
      region: int | None = None,
      dofs: Sequence[int] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      csv: str | None = None,
      file_add: str | None = None,
      tcp: tuple[str, int] | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._element_family(
        "ConditionalElement",
        response_args,
        elements,
        ele_range,
        region,
        dofs,
        time,
        None,
        None,
        file,
        xml,
        binary,
        csv,
        file_add,
        tcp,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        control_recorder,
        dofs_first,
      )

  def _drift_family(
      self,
      type_name: str,
      i_nodes: Sequence[int],
      j_nodes: Sequence[int],
      dofs: Sequence[int] | int = 1,
      perp_dirn: int = 2,
      time: bool = False,
      dT: float | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      nees: str | None = None,
      file_csv: str | None = None,
      headings_file: str | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      control_recorder: int | None = None,
      dirs: Sequence[str] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      if isinstance(dofs, int):
        dof_list: list[int] = [dofs]
      else:
        dof_list = [int(d) for d in dofs]
      args: list[Any] = []
      if file is not None:
        args.extend(["-file", file])
      if xml is not None:
        args.extend(["-xml", xml])
      if headings_file is not None:
        args.extend(["-headings", headings_file])
      if file_csv is not None:
        args.extend(["-fileCSV", file_csv])
      if binary is not None:
        args.extend(["-binary", binary])
      if nees is not None:
        args.extend(["-nees", nees])
      if close_on_write:
        args.append("-closeOnWrite")
      if scientific:
        args.append("-scientific")
      if precision is not None:
        args.extend(["-precision", precision])
      args.extend(["-iNode", *i_nodes])
      args.extend(["-jNode", *j_nodes])
      args.extend(["-dof", *dof_list])
      args.extend(["-perpDirn", perp_dirn])
      if time:
        args.append("-time")
      if dT is not None:
        args.extend(["-dT", dT])
      if dirs is not None:
        for direction in dirs:
          args.extend(["-dir", direction])
      self._apply_common_css_options(args, process, proc_grp_num, control_recorder, dofs_first)
      return self._owner._recorder_raw(type_name, *args)

  def Drift(
      self,
      i_nodes: Sequence[int],
      j_nodes: Sequence[int],
      dofs: Sequence[int] | int = 1,
      perp_dirn: int = 2,
      dirs: Sequence[str] | None = None,
      time: bool = False,
      dT: float | None = None,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      nees: str | None = None,
      file_csv: str | None = None,
      headings_file: str | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._drift_family(
        "Drift",
        i_nodes,
        j_nodes,
        dofs,
        perp_dirn,
        time,
        dT,
        file,
        xml,
        binary,
        nees,
        file_csv,
        headings_file,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dirs,
        dofs_first,
      )

  def EnvelopeDrift(
      self,
      i_nodes: Sequence[int],
      j_nodes: Sequence[int],
      dofs: Sequence[int] | int = 1,
      perp_dirn: int = 2,
      dirs: Sequence[str] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      nees: str | None = None,
      file_csv: str | None = None,
      headings_file: str | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._drift_family(
        "EnvelopeDrift",
        i_nodes,
        j_nodes,
        dofs,
        perp_dirn,
        time,
        None,
        file,
        xml,
        binary,
        nees,
        file_csv,
        headings_file,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dirs,
        dofs_first,
      )

  def ResidDrift(
      self,
      i_nodes: Sequence[int],
      j_nodes: Sequence[int],
      dofs: Sequence[int] | int = 1,
      perp_dirn: int = 2,
      dirs: Sequence[str] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      nees: str | None = None,
      file_csv: str | None = None,
      headings_file: str | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._drift_family(
        "ResidDrift",
        i_nodes,
        j_nodes,
        dofs,
        perp_dirn,
        time,
        None,
        file,
        xml,
        binary,
        nees,
        file_csv,
        headings_file,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        None,
        dirs,
        dofs_first,
      )

  def ConditionalDrift(
      self,
      i_nodes: Sequence[int],
      j_nodes: Sequence[int],
      control_recorder: int,
      dofs: Sequence[int] | int = 1,
      perp_dirn: int = 2,
      dirs: Sequence[str] | None = None,
      time: bool = False,
      file: str | None = None,
      xml: str | None = None,
      binary: str | None = None,
      nees: str | None = None,
      file_csv: str | None = None,
      headings_file: str | None = None,
      close_on_write: bool = False,
      precision: int | None = None,
      scientific: bool = False,
      process: str | Sequence[str] | None = None,
      proc_grp_num: int | Sequence[int] | None = None,
      dofs_first: bool = False,
    ) -> Any:
      return self._drift_family(
        "ConditionalDrift",
        i_nodes,
        j_nodes,
        dofs,
        perp_dirn,
        time,
        None,
        file,
        xml,
        binary,
        nees,
        file_csv,
        headings_file,
        close_on_write,
        precision,
        scientific,
        process,
        proc_grp_num,
        control_recorder,
        dirs,
        dofs_first,
      )

  def Generic(self, type: str, *args: list[str]) -> Any:
      return self._owner._recorder_raw(type, *args)
