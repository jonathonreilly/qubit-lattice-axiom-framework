use strict;
use warnings;
use Digest::SHA;
my $root="../dl/nov-source/OpenAI-YM-20261104-c1bb5a5566b2bad9d593980d470439f815895317";
my $file="$root/SOURCES.sha256";
open my $s,'<',$file or die $!;
my $blob=Digest::SHA->new(1);
$blob->add("blob ".(-s $file)."\0");
$blob->addfile($s);
die 'manifest blob mismatch' unless $blob->hexdigest eq '35630d375e2e23d909d906aaebae34531c0b4a5c';
seek $s,0,0 or die $!;
my $ok=0;
while(<$s>){
 chomp;
 m{\A([a-f0-9]{64})  ([\w./-]+)\z} or die "bad manifest path";
 my ($hash,$p)=($1,$2);
 die if $p=~/\.\./;
 open my $f,'<',"$root/$p" or die $!;
 my $sha=Digest::SHA->new(256);
 $sha->addfile($f);
 close $f or die $!;
 die "digest mismatch $p" unless $hash eq $sha->hexdigest;
 $ok++;
}
close $s or die $!;
print "Git manifest blob matched and SHA256 checked for $ok files\n";

