use strict;
use warnings;
use IO::Uncompress::Gunzip qw($GunzipError);
use Digest::SHA qw(sha1_hex);
my $rx=qr/$ARGV[0]/;
my $archive="source.tar.gz";
open(my $idx,'<','all-lean.tsv') or die $!;
my %manifest;
while (<$idx>) { chomp; my ($name,$hash)=split(/\t/); $manifest{$name}=$hash }
close $idx;
my $gun=IO::Uncompress::Gunzip->new($archive) or die "$GunzipError";
sub chars {
 my $n=shift; my $out='';
 while ($n>0) { my $b; my $r=$gun->read($b,$n); die "read error" unless $r && $r>0; $n-=$r; $out.=$b }
 return $out;
}
my $pathNext="";
while (1) {
 my $hdr=chars(512); last if $hdr eq "\0"x512;
 my ($name,$octal,$type,$prefix)=unpack('Z100x24Z12x20ax188Z155',$hdr);
 die "tar format" unless $octal=~/^[0-7 ]+$/;
 my $size=oct $octal;
 die "tar size" if $size>64*1024*1024;
 my $data=substr(chars(int(($size+511)/512)*512),0,$size);
 if ($type eq "x" || $type eq "g") {
  $pathNext=$1 if $data =~ /(?:^|\n)\d+ path=(.+)\n/;
  next
 }
 if ($type eq "L") { $pathNext=unpack('Z*',$data); next }
 my $key=$pathNext || ($prefix?"$prefix/$name":$name); $pathNext='';
 $key=~s!^[^/]+/!!; next unless exists $manifest{$key};
 die "hash $key" unless sha1_hex("blob $size\0".$data) eq $manifest{$key};
 delete $manifest{$key};
 my $line=0;
 for (split(/\n/,$data)) { ++$line; print "$key:$line:$_\n" if /$rx/ }
}
die "missing ".scalar(keys %manifest)." keys" if keys %manifest;
close $gun or die $GunzipError;
print STDERR "all Lean files verified\n";
