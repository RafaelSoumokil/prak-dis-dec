from concurrent import futures
from pathlib import Path

import grpc
from sqlmodel import Field, Session, SQLModel, create_engine, select

import service_pb2
import service_pb2_grpc

DB_PATH = Path(__file__).resolve().parents[2] / "db" / "departemen-sdm.db"
engine = create_engine(f"sqlite:///{DB_PATH.as_posix()}")


class Pegawai(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    kode_golongan: str
    nama: str
    aktif: bool
    rating_kinerja: float


class PegawaiServiceServicer(service_pb2_grpc.PegawaiServiceServicer):
    def GetPegawai(self, request, context):
        with Session(engine) as session:
            statement = select(Pegawai).where(Pegawai.id == request.id)
            pegawai = session.exec(statement).first()
            if pegawai is None:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details(f"Pegawai dengan id {request.id} tidak ditemukan")
                return service_pb2.PegawaiResponse()

            return service_pb2.PegawaiResponse(
                id=pegawai.id,
                kode_golongan=pegawai.kode_golongan,
                nama=pegawai.nama,
                aktif=pegawai.aktif,
                rating_kinerja=pegawai.rating_kinerja,
            )


def serve():
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_PegawaiServiceServicer_to_server(
        PegawaiServiceServicer(), server
    )
    server.add_insecure_port("[::]:50051")
    print("Server started. Listening on port 50051...")
    server.start()
    server.wait_for_termination()


if __name__ == "__main__":
    serve()
