LAPORAN PRAKTIKUM
Sistem Terdistribusi dan Terdesentralisasi
Modul 9 — Arsitektur Microservices untuk Sistem Terdistribusi:
GraphQL dan gRPC
Nama	: Rafael Natalino Soumokil
NIM	: 255410022
Program Studi	: Informatika






PROGRAM STUDI INFORMATIKA
FAKULTAS TEKNOLOGI INFORMASI
UNIVERSITAS TEKNOLOGI DIGITAL INDONESIA
2026

 1. Pendahuluan
1.1 Tujuan Praktikum
Praktikum ini bertujuan agar mahasiswa mampu membangun dua bentuk layanan backend pada arsitektur microservices, yaitu GraphQL dan gRPC, di atas database SQLite yang sama. Secara rinci tujuan praktikum adalah:
1.	Membangun GraphQL server menggunakan pustaka Strawberry dan SQLModel.
2.	Menguji GraphQL server melalui GraphQL Explorer (GraphiQL) dan client berbasis pustaka gql.
3.	Mendefinisikan service.proto, mengompilasinya menjadi stub, lalu membangun gRPC server dan client.
4.	Menerapkan kedua mekanisme tersebut pada tabel SQLite baru yang memuat tipe INT, CHAR, VARCHAR, BOOLEAN, dan FLOAT.
1.2 Lingkungan Praktikum
Modul asli menggunakan Linux dengan Python 3.14.5 yang dipin melalui uv. Praktikum ini dijalankan pada Windows 11 dengan Python 3.13.17 yang tersedia di mesin, tetap melalui uv. Perbedaan versi ini tidak memengaruhi API Strawberry, gql, grpcio, maupun SQLModel yang digunakan.
Komponen	Versi / Keterangan
Sistem operasi	Windows 11 (x64), terminal Git Bash / Command Prompt
Python	3.13.17 (virtual environment dibuat dengan uv)
uv	0.13.1 (x86_64-pc-windows-msvc)
GraphQL server	strawberry-graphql 0.315.5, SQLModel 0.0.38, Uvicorn 0.47.0
GraphQL client	gql 4.0.0, aiohttp 3.13.5
gRPC	grpcio 1.80.0, grpcio-tools 1.80.0, protobuf 6.33.6

Catatan penyajian: gambar terminal pada laporan ini adalah render grafik dari keluaran terminal asli yang dijalankan saat praktikum (bukan tangkapan layar simulasi), sedangkan gambar GraphiQL adalah tangkapan layar peramban yang sebenarnya.
 
Gambar 1. Versi Python dan uv yang digunakan, serta isi .python-version dari modul.
2. Struktur Proyek dan Persiapan Environment
Arsip src-09.zip diekstrak sehingga membentuk empat direktori kerja. Setiap direktori memiliki virtual environment dan daftar paketnya sendiri agar dependensi server dan client tidak saling bercampur. Untuk kebutuhan tugas, ditambahkan direktori tugas dengan pola yang sama.
Direktori	Isi
src/graphql/server	graphql_server.py (server Strawberry), requirements.txt
src/graphql/client	graphql-client.py (client gql), requirements.txt
src/grpc/server	service.proto, service_pb2.py, service_pb2_grpc.py, server.py
src/grpc/client	service.proto, stub hasil kompilasi, client.py
tugas/db	init_db.py dan departemen-sdm.db (tabel pegawai)
tugas/graphql/*	Server dan client GraphQL untuk tabel pegawai (Tugas 1)
tugas/grpc/*	Proto, server, dan client gRPC untuk tabel pegawai (Tugas 2)

Langkah pembuatan environment dan instalasi paket dijalankan di setiap direktori:
cd src/graphql/server
uv venv .venv --python 3.13
uv pip install -r requirements.txt --python .venv\Scripts\python.exe

# pada Command Prompt / PowerShell, aktivasi venv dengan:
.venv\Scripts\activate
# pada Git Bash:
source .venv/Scripts/activate
Perintah di atas diulang untuk src/graphql/client, src/grpc/server, src/grpc/client, serta direktori tugas. Berikut keluaran instalasi pada src/graphql/server.
 
Gambar 2. Instalasi paket GraphQL server dengan uv (keluaran asli; sebagian daftar paket dipotong).
3. Praktik GraphQL
GraphQL adalah spesifikasi query language untuk API. Client mengirim query yang menyebutkan field yang dibutuhkan saja, dan server mengembalikan JSON dengan bentuk yang mengikuti query tersebut. Pada praktikum ini server dibangun dengan Strawberry dan model data SQLModel.
3.1 GraphQL Server
Berkas server dari modul bernama graphql-server.py. Karena Python tidak dapat mengimpor nama modul yang mengandung tanda hubung, berkas diubah namanya menjadi graphql_server.py tanpa mengubah isi kode.
graphql_server.py
import typing
import strawberry
from sqlmodel import Field, Session, SQLModel, create_engine, select


@strawberry.type
class Sdm(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    npp: str
    nama: str


engine = create_engine("sqlite:///departemen-sdm.db")

def get_sdms():
    # SQLModel select statement
    with Session(engine) as session:
        statement = select(Sdm)
        results = session.exec(statement).all()
    return results


@strawberry.type
class Query:
    sdms: typing.List[Sdm] = strawberry.field(resolver=get_sdms)


schema = strawberry.Schema(query=Query)
Server dijalankan dengan perintah berikut, lalu dibiarkan tetap aktif:
cd src/graphql/server
.venv/Scripts/strawberry.exe dev graphql_server -p 8000
# atau, setelah venv aktif:
strawberry dev graphql_server -p 8000
 
Gambar 3. Server Strawberry berjalan pada http://localhost:8000/graphql.
3.2 GraphQL Explorer (GraphiQL)
GraphQL Explorer diakses melalui peramban pada alamat http://localhost:8000/graphql. Query dituliskan di panel kiri, kemudian tombol Execute query (Ctrl+Enter) menjalankannya dan hasil JSON muncul di panel kanan.
query getSdms {
  sdms {
    id
    npp
    nama
  }
}
 
Gambar 4. GraphiQL menampilkan tiga baris tabel sdm dari database.
3.3 GraphQL Client
Client menggunakan pustaka gql dengan transport AIOHTTP. Query dikirim secara asinkron dan hasilnya berupa Python dictionary.
graphql-client.py
import asyncio

from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport


async def main():

    # Select your transport with a defined url endpoint
    transport = AIOHTTPTransport(url="http://localhost:8000/graphql")

    # Create a GraphQL client using the defined transport
    client = Client(transport=transport)

    # Provide a GraphQL query
    query = gql(
        """
        query getSdms {
          sdms {
            id
            npp
            nama
          }
        }
    """
    )

    # Using `async with` on the client will start a connection on the transport
    # and provide a `session` variable to execute queries on this connection
    async with client as session:

        # Execute the query
        result = await session.execute(query)
        print(result)


asyncio.run(main())
cd src/graphql/client
.venv/Scripts/python.exe graphql-client.py
 
Gambar 5. Hasil query client GraphQL: seluruh data sdm.
4. Praktik gRPC
gRPC memakai Protocol Buffers sebagai format serialisasi dan kontrak layanan. Kontrak dituliskan pada file .proto, lalu dikompilasi menjadi stub yang dipakai bersama oleh server dan client. Stub hasil kompilasi tidak boleh diedit manual; perubahan dilakukan pada .proto dan kompilasi diulang.
4.1 service.proto dan Kompilasi
service.proto (sama untuk server dan client)
syntax = "proto3";

package mydb;

message SdmRequest {
  int32 id = 1;
}

message SdmResponse {
  int32 id = 1;
  string npp = 2;
  string nama = 3;
}

service SdmService {
  rpc GetSdm (SdmRequest) returns (SdmResponse);
}
cd src/grpc/server
.venv/Scripts/python.exe -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
# perintah yang sama dijalankan di src/grpc/client
 
Gambar 6. Kompilasi service.proto menghasilkan service_pb2.py dan service_pb2_grpc.py.
4.2 gRPC Server
Server membuka port 50051, mencari satu baris berdasarkan id, lalu mengubah hasil SQLModel menjadi pesan protobuf. Jika id tidak ditemukan, server mengembalikan status NOT_FOUND.
server.py (baris return untuk data tidak ditemukan sudah diperbaiki)
import grpc
from concurrent import futures
from sqlmodel import Field, Session, SQLModel, create_engine, select

# Import generated stubs
import service_pb2
import service_pb2_grpc

class Sdm(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    npp: str
    nama: str

engine = create_engine("sqlite:///departemen-sdm.db")

class SdmServiceServicer(service_pb2_grpc.SdmServiceServicer):
    def GetSdm(self, request, context):
        with Session(engine) as session:
            statement = select(Sdm).where(Sdm.id == request.id)
            results = session.exec(statement)
            sdm_result = results.first()
            if sdm_result is None:
                context.set_code(grpc.StatusCode.NOT_FOUND)
                context.set_details("User not found")
                return service_pb2.SdmResponse()

            return service_pb2.SdmResponse(
                id = sdm_result.id,
                npp = sdm_result.npp,
                nama = sdm_result.nama,
            )

def serve():
    # Initialize the server
    server = grpc.server(futures.ThreadPoolExecutor(max_workers=10))
    service_pb2_grpc.add_SdmServiceServicer_to_server(SdmServiceServicer(), server)

    # Listen on port 50051
    server.add_insecure_port('[::]:50051')
    print("Server started. Listening on port 50051...")

    server.start()
    server.wait_for_termination()

if __name__ == '__main__':
    serve()
Pada source asli, cabang data tidak ditemukan mengembalikan user_pb2.SdmResponse(). Variabel user_pb2 tidak pernah diimpor sehingga muncul NameError ketika id yang diminta tidak ada. Baris tersebut diperbaiki menjadi service_pb2.SdmResponse() agar client menerima status NOT_FOUND sebagaimana mestinya.
4.3 gRPC Client
Client membuat channel ke localhost:50051, membentuk stub SdmServiceStub, lalu mengirim dua request: id 1 yang ada di database dan id 10000 yang tidak ada.
client.py
import grpc
import service_pb2
import service_pb2_grpc

def run_client():
    # Create a connection (channel) to the server
    with grpc.insecure_channel('localhost:50051') as channel:
        # Create a stub (the client)
        stub = service_pb2_grpc.SdmServiceStub(channel)

        request = service_pb2.SdmRequest(id=1)

        try:
            response = stub.GetSdm(request)
            print(f"Sdm Name: {response.nama}")
        except grpc.RpcError as e:
            print(f"Error: {e.code()} - {e.details()}")

        request_not_found = service_pb2.SdmRequest(id=10000)

        try:
            response = stub.GetSdm(request_not_found)
            print(f"Sdm Name: {response.nama}")
        except grpc.RpcError as e:
            print(f"Error: {e.code()} - {e.details()}")


if __name__ == '__main__':
    run_client()
cd src/grpc/server
.venv/Scripts/python.exe -u server.py     # terminal 1
cd src/grpc/client
.venv/Scripts/python.exe client.py        # terminal 2
 
Gambar 7. Server gRPC melayani id 1 dan menolak id 10000 dengan NOT_FOUND.
5. Tugas 1 — GraphQL untuk Tabel Pegawai
Tugas pertama meminta endpoint GraphQL untuk tabel SQLite yang memiliki satu primary key dan memuat tipe INT, CHAR, VARCHAR, BOOLEAN, serta FLOAT, lengkap dengan client yang mengambil seluruh data. Tabel pegawai dibuat pada database departemen-sdm.db yang sama.
5.1 Rancangan Tabel dan Data
Kolom	Tipe SQLite	Tipe GraphQL	Contoh nilai
id	INTEGER PRIMARY KEY (INT)	Int!	1
kode_golongan	CHAR(2)	String!	A1
nama	VARCHAR(60)	String!	Budi Santoso
aktif	BOOLEAN	Boolean!	true
rating_kinerja	FLOAT	Float!	3.75

SQLite menyimpan BOOLEAN sebagai bilangan 0/1, tetapi deklarasi tipe BOOLEAN tetap ditulis agar sesuai ketentuan tugas. SQLModel memetakan kolom tersebut ke bool sehingga GraphQL mengembalikan nilai true/false.
tugas/db/init_db.py
import sqlite3

conn = sqlite3.connect("departemen-sdm.db")
cur = conn.cursor()

cur.execute("DROP TABLE IF EXISTS pegawai")
cur.execute(
    """
    CREATE TABLE pegawai (
        id INTEGER PRIMARY KEY,
        kode_golongan CHAR(2),
        nama VARCHAR(60),
        aktif BOOLEAN,
        rating_kinerja FLOAT
    )
    """
)

data = [
    (1, "A1", "Budi Santoso", 1, 3.75),
    (2, "B2", "Siti Aminah", 1, 4.20),
    (3, "A2", "Rudi Hartono", 0, 2.85),
    (4, "C1", "Dewi Lestari", 1, 3.40),
    (5, "B1", "Agus Prasetyo", 0, 3.05),
]
cur.executemany("INSERT INTO pegawai VALUES (?, ?, ?, ?, ?)", data)
conn.commit()

print("Skema tabel:")
for row in cur.execute("SELECT sql FROM sqlite_master WHERE name = 'pegawai'"):
    print(row[0])

print("\nIsi tabel pegawai:")
for row in cur.execute("SELECT * FROM pegawai"):
    print(row)

conn.close()
cd tugas/db
python init_db.py
 
Gambar 8. Skema dan lima baris data tabel pegawai pada departemen-sdm.db.
5.2 GraphQL Server Tabel Pegawai
Server mengikuti pola praktik, dengan dua penyesuaian. Pertama, path database dihitung dari lokasi berkas agar server dapat dijalankan dari direktori mana pun. Kedua, StrawberryConfig(auto_camel_case=False) dipakai supaya nama field GraphQL sama persis dengan nama kolom (kode_golongan, rating_kinerja), bukan versi camelCase.
tugas/graphql/server/pegawai_server.py
import typing
from pathlib import Path

import strawberry
from sqlmodel import Field, Session, SQLModel, create_engine, select
from strawberry.schema.config import StrawberryConfig

DB_PATH = Path(__file__).resolve().parents[2] / "db" / "departemen-sdm.db"
engine = create_engine(f"sqlite:///{DB_PATH.as_posix()}")


@strawberry.type
class Pegawai(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    kode_golongan: str
    nama: str
    aktif: bool
    rating_kinerja: float


def get_pegawai():
    with Session(engine) as session:
        statement = select(Pegawai)
        results = session.exec(statement).all()
    return results


@strawberry.type
class Query:
    pegawai: typing.List[Pegawai] = strawberry.field(resolver=get_pegawai)


schema = strawberry.Schema(
    query=Query, config=StrawberryConfig(auto_camel_case=False)
)
Perintah menjalankan server GraphQL tugas
cd tugas/graphql/server
.venv/Scripts/strawberry.exe dev pegawai_server -p 8000
5.3 GraphQL Client Tabel Pegawai
Client meminta kelima field untuk semua baris, lalu mencetaknya satu baris per pegawai agar mudah dibaca.
tugas/graphql/client/pegawai_client.py
import asyncio

from gql import Client, gql
from gql.transport.aiohttp import AIOHTTPTransport


async def main():
    transport = AIOHTTPTransport(url="http://localhost:8000/graphql")
    client = Client(transport=transport)

    query = gql(
        """
        query getPegawai {
          pegawai {
            id
            kode_golongan
            nama
            aktif
            rating_kinerja
          }
        }
        """
    )

    async with client as session:
        result = await session.execute(query)
        for row in result["pegawai"]:
            print(
                f"{row['id']:<3} {row['kode_golongan']:<3} {row['nama']:<16} "
                f"aktif={row['aktif']!s:<5} rating={row['rating_kinerja']}"
            )


asyncio.run(main())
5.4 Hasil Pengujian
Pengujian dilakukan dua kali: melalui GraphiQL di peramban dan melalui script client. Kedua jalur mengembalikan data yang sama, termasuk nilai boolean dan float.
 
Gambar 9. GraphiQL menjalankan query getPegawai pada server tugas.
cd tugas/graphql/client
.venv/Scripts/python.exe pegawai_client.py
 
Gambar 10. Server GraphQL tugas berjalan dan client mencetak seluruh data pegawai.
6. Tugas 2 — gRPC untuk Tabel Pegawai
Tugas kedua meminta kontrak protobuf untuk seluruh kolom tabel pegawai, kompilasi kontrak, server gRPC, dan client yang mengambil salah satu data berdasarkan id.
6.1 service.proto Tabel Pegawai
tugas/grpc/server/service.proto (disalin identik ke sisi client)
syntax = "proto3";

package kepegawaian;

message PegawaiRequest {
  int32 id = 1;
}

message PegawaiResponse {
  int32 id = 1;
  string kode_golongan = 2;
  string nama = 3;
  bool aktif = 4;
  float rating_kinerja = 5;
}

service PegawaiService {
  rpc GetPegawai (PegawaiRequest) returns (PegawaiResponse);
}
Perintah kompilasi proto di server dan client
cd tugas/grpc/server
.venv/Scripts/python.exe -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
cd ../client
.venv/Scripts/python.exe -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
 
Gambar 11. Kompilasi proto tugas menghasilkan stub untuk server dan client.
6.2 gRPC Server Tabel Pegawai
tugas/grpc/server/pegawai_server.py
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
6.3 gRPC Client Tabel Pegawai
Client meminta id 4 yang ada pada tabel dan id 99 yang tidak ada. Kasus kedua membuktikan penanganan status NOT_FOUND berjalan tanpa error server.
tugas/grpc/client/pegawai_client.py
import grpc

import service_pb2
import service_pb2_grpc


def tampilkan_pegawai(stub, pegawai_id):
    request = service_pb2.PegawaiRequest(id=pegawai_id)
    try:
        response = stub.GetPegawai(request)
        print(f"id             : {response.id}")
        print(f"kode_golongan  : {response.kode_golongan}")
        print(f"nama           : {response.nama}")
        print(f"aktif          : {response.aktif}")
        print(f"rating_kinerja : {response.rating_kinerja:.2f}")
    except grpc.RpcError as e:
        print(f"Error: {e.code()} - {e.details()}")


def run_client():
    with grpc.insecure_channel("localhost:50051") as channel:
        stub = service_pb2_grpc.PegawaiServiceStub(channel)

        print("== Request id = 4 (ada) ==")
        tampilkan_pegawai(stub, 4)

        print("\n== Request id = 99 (tidak ada) ==")
        tampilkan_pegawai(stub, 99)


if __name__ == "__main__":
    run_client()
6.4 Hasil Pengujian
cd tugas/grpc/server
.venv/Scripts/python.exe -u pegawai_server.py   # terminal 1
cd tugas/grpc/client
.venv/Scripts/python.exe pegawai_client.py      # terminal 2
 
Gambar 12. Client gRPC menerima data id 4 dan status NOT_FOUND untuk id 99.
7. Kesimpulan
•	GraphQL: Memindahkan kendali bentuk respons ke client: query menentukan field yang diambil, sehingga satu endpoint dapat melayani berbagai kebutuhan pembacaan.
•	Pemetaan field: Field pada GraphQL diturunkan dari model. Secara default Strawberry mengubah snake_case menjadi camelCase; perilaku ini dapat dimatikan melalui StrawberryConfig.
•	gRPC: Berorientasi kontrak. service.proto adalah sumber kebenaran, dan stub hasil kompilasi harus identik di server dan client agar serialisasi protobuf cocok.
•	Penanganan error: Kegagalan mengambil data sebaiknya dilaporkan sebagai status baku (NOT_FOUND) dengan detail yang jelas, bukan sebagai respons kosong tanpa penjelasan.
•	Portabilitas: Kode modul berjalan pada Windows setelah tiga penyesuaian kecil: nama berkas tanpa tanda hubung, interpreter Python yang tersedia, dan perbaikan referensi user_pb2 pada server gRPC.
Lampiran A. Ringkasan Perintah
Keperluan	Perintah
Buat venv	uv venv .venv --python 3.13
Instal paket	uv pip install -r requirements.txt --python .venv\Scripts\python.exe
Aktifkan venv (cmd)	.venv\Scripts\activate
GraphQL server	strawberry dev graphql_server -p 8000
GraphQL client	python graphql-client.py
Kompilasi proto	python -m grpc_tools.protoc -I. --python_out=. --grpc_python_out=. service.proto
gRPC server	python -u server.py
gRPC client	python client.py
GraphQL Explorer	http://localhost:8000/graphql

Lampiran B. Catatan Teknis
Tiga hal yang tidak tampak pada modul tetapi diperlukan ketika praktikum dijalankan di Windows dijelaskan berikut agar hasil dapat direproduksi.
1.	Berkas graphql-server.py tidak dapat diimpor oleh strawberry dev karena tanda hubung bukan karakter sah pada nama modul Python. Berkas diganti nama menjadi graphql_server.py.
2.	Modul memin Python 3.14.5 untuk Linux. Pada mesin Windows dipakai Python 3.13.17; seluruh paket pada requirements.txt memiliki wheel yang kompatibel.
3.	Pada server gRPC praktik, cabang data tidak ditemukan memanggil user_pb2 yang tidak terdefinisi. Perbaikan satu baris menjadi service_pb2 membuat client menerima status NOT_FOUND, bukan NameError pada server.
Seluruh gambar terminal dibuat dengan merender teks keluaran asli dari sesi praktikum. Tidak ada keluaran yang dikarang atau disim

